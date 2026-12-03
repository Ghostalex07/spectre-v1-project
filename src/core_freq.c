/* Frecuencia del núcleo con una cadena de sumas dependientes.
 *
 * La cadena son sumas enteras `addq $1, %reg` dependientes: cada una necesita
 * el resultado de la anterior y, en Zen 2/Zen 3, la latencia documentada de
 * `add` registro-registro es 1 ciclo. Si se ejecutan N sumas, el tiempo de la
 * cadena es N ciclos de núcleo. La medida se hace con rdtscp y se convierte a
 * tiempo con la frecuencia TSC estimada (o con --tsc-mhz).
 *
 * frecuencia_nucleo_GHz = N_sumas / tiempo_ns
 *
 * El bloque de ensamblador emite 1000 sumas por iteración del bucle C. El
 * coste de rama del bucle es ~1 ciclo por cada 1000 sumas (< 0,2 %).
 */
#include "common.h"

#include <errno.h>
#include <sched.h>
#include <time.h>

#define ADDS_PER_BLOCK 1000ULL
#define DEFAULT_ADDS 200000000ULL
#define DEFAULT_REPS 10ULL
#define DEFAULT_WARMUP_ADDS 20000000ULL
#define DEFAULT_TSC_INTERVAL_MS 100

static volatile uint64_t core_sink;

static void usage(const char *prog) {
    fprintf(stderr,
            "Uso: %s [opciones]\n"
            "  --machine-id ID        Identificador del equipo\n"
            "  --session-id ID        Sesión de medida (o SESSION_ID)\n"
            "  --phase ETIQUETA       before/after u otra etiqueta (defecto before)\n"
            "  --adds N               Sumas dependientes por repetición "
            "(defecto %llu; múltiplo de %llu)\n"
            "  --reps N               Repeticiones (defecto %llu)\n"
            "  --warmup-adds N        Sumas de calentamiento (defecto %llu)\n"
            "  --tsc-mhz MHZ          Frecuencia TSC; si falta se estima\n"
            "  --tsc-interval-ms N    Intervalo de estimación del TSC (defecto %d)\n"
            "  --out FILE             CSV de salida (defecto stdout)\n"
            "  --help                 Muestra esta ayuda\n",
            prog, DEFAULT_ADDS, ADDS_PER_BLOCK, DEFAULT_REPS,
            DEFAULT_WARMUP_ADDS, DEFAULT_TSC_INTERVAL_MS);
}

static int parse_ull(const char *s, unsigned long long *out) {
    if (!s || !*s) return -1;
    errno = 0;
    char *end = NULL;
    unsigned long long value = strtoull(s, &end, 10);
    if (errno != 0 || !end || *end != '\0') return -1;
    *out = value;
    return 0;
}

static int parse_double(const char *s, double *out) {
    if (!s || !*s) return -1;
    errno = 0;
    char *end = NULL;
    double value = strtod(s, &end);
    if (errno != 0 || !end || *end != '\0' || value < 0.0) return -1;
    *out = value;
    return 0;
}

static void iso_timestamp(char *out, size_t size) {
    time_t now = time(NULL);
    struct tm tm;
    if (gmtime_r(&now, &tm) == NULL ||
        strftime(out, size, "%Y-%m-%dT%H:%M:%SZ", &tm) == 0) {
        snprintf(out, size, "unknown");
    }
}

static void sleep_ms(long ms) {
    struct timespec req;
    req.tv_sec = ms / 1000;
    req.tv_nsec = (ms % 1000) * 1000000L;
    while (nanosleep(&req, &req) != 0 && errno == EINTR) {
    }
}

/* Cadena de sumas dependientes. `.rept` evita escribir 1000 líneas a mano y
 * el operando "+r" obliga al compilador a mantener la dependencia. */
__attribute__((noinline))
static uint64_t add_chain(uint64_t seed, unsigned long long blocks) {
    uint64_t acc = seed;
    for (unsigned long long i = 0; i < blocks; i++) {
        __asm__ __volatile__(
            ".rept 1000\n\t"
            "addq $1, %0\n\t"
            ".endr"
            : "+r"(acc));
    }
    return acc;
}

static uint64_t measure_chain(uint64_t seed, unsigned long long blocks) {
    lfence();
    uint64_t t0 = rdtscp();
    uint64_t acc = add_chain(seed, blocks);
    lfence();
    uint64_t t1 = rdtscp();
    core_sink = acc;
    return t1 - t0;
}

static double estimate_tsc_mhz(long interval_ms) {
    struct timespec start, end;
    if (clock_gettime(CLOCK_MONOTONIC_RAW, &start) != 0) return 0.0;
    uint64_t t0 = rdtscp();
    sleep_ms(interval_ms);
    uint64_t t1 = rdtscp();
    if (clock_gettime(CLOCK_MONOTONIC_RAW, &end) != 0) return 0.0;
    int64_t wall_ns = (int64_t)(end.tv_sec - start.tv_sec) * 1000000000LL +
                      (int64_t)(end.tv_nsec - start.tv_nsec);
    if (wall_ns <= 0) return 0.0;
    return (double)(t1 - t0) * 1000.0 / (double)wall_ns;
}

int main(int argc, char **argv) {
    const char *machine_id = NULL;
    const char *session_id = getenv("SESSION_ID");
    const char *phase = "before";
    const char *out_path = NULL;
    unsigned long long adds = DEFAULT_ADDS;
    unsigned long long reps = DEFAULT_REPS;
    unsigned long long warmup_adds = DEFAULT_WARMUP_ADDS;
    double tsc_mhz = 0.0;
    long tsc_interval_ms = DEFAULT_TSC_INTERVAL_MS;

    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--help") == 0) {
            usage(argv[0]);
            return 0;
        } else if (strcmp(argv[i], "--machine-id") == 0 && i + 1 < argc) {
            machine_id = argv[++i];
        } else if (strcmp(argv[i], "--session-id") == 0 && i + 1 < argc) {
            session_id = argv[++i];
        } else if (strcmp(argv[i], "--phase") == 0 && i + 1 < argc) {
            phase = argv[++i];
        } else if (strcmp(argv[i], "--adds") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &adds) != 0) {
                fprintf(stderr, "error: --adds no es válido\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--reps") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &reps) != 0) {
                fprintf(stderr, "error: --reps no es válido\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--warmup-adds") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &warmup_adds) != 0) {
                fprintf(stderr, "error: --warmup-adds no es válido\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--tsc-mhz") == 0 && i + 1 < argc) {
            if (parse_double(argv[++i], &tsc_mhz) != 0) {
                fprintf(stderr, "error: --tsc-mhz no es válido\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--tsc-interval-ms") == 0 && i + 1 < argc) {
            unsigned long long value = 0;
            if (parse_ull(argv[++i], &value) != 0 || value == 0 ||
                value > 10000) {
                fprintf(stderr, "error: --tsc-interval-ms no es válido\n");
                return 2;
            }
            tsc_interval_ms = (long)value;
        } else if (strcmp(argv[i], "--out") == 0 && i + 1 < argc) {
            out_path = argv[++i];
        } else {
            fprintf(stderr, "error: opción desconocida o incompleta: %s\n",
                    argv[i]);
            usage(argv[0]);
            return 2;
        }
    }

    if (adds == 0 || adds % ADDS_PER_BLOCK != 0) {
        fprintf(stderr, "error: --adds debe ser múltiplo de %llu\n",
                ADDS_PER_BLOCK);
        return 2;
    }
    if (warmup_adds % ADDS_PER_BLOCK != 0) {
        fprintf(stderr, "error: --warmup-adds debe ser múltiplo de %llu\n",
                ADDS_PER_BLOCK);
        return 2;
    }
    if (reps == 0) {
        fprintf(stderr, "error: --reps debe ser > 0\n");
        return 2;
    }

    if (tsc_mhz <= 0.0) {
        tsc_mhz = estimate_tsc_mhz(tsc_interval_ms);
        if (tsc_mhz <= 0.0) {
            fprintf(stderr, "error: no se pudo estimar la frecuencia TSC\n");
            return 1;
        }
    }

    const char *session = (session_id && *session_id) ? session_id : "manual";
    char timestamp[32];
    iso_timestamp(timestamp, sizeof timestamp);
    int cpu = sched_getcpu();

    machine_info mi;
    machine_info_init(&mi, machine_id);

    FILE *out = stdout;
    if (out_path && strcmp(out_path, "-") != 0) {
        out = fopen(out_path, "w");
        if (!out) {
            fprintf(stderr, "error: no se pudo abrir %s: %s\n", out_path,
                    strerror(errno));
            return 1;
        }
    }

    fputs("machine_id,session_id,timestamp,phase,repetition,adds,tsc_delta,"
          "tsc_mhz,time_ns,core_freq_ghz,cpu_pinned\n",
          out);

    /* Calentamiento para que el gobernador y el turbo se estabilicen antes de
     * la primera repetición medida. */
    if (warmup_adds > 0) {
        uint64_t acc = add_chain(0x9e3779b97f4a7c15ULL,
                                 warmup_adds / ADDS_PER_BLOCK);
        core_sink = acc;
    }

    for (unsigned long long rep = 0; rep < reps; rep++) {
        uint64_t tsc_delta =
            measure_chain(0x9e3779b97f4a7c15ULL + rep, adds / ADDS_PER_BLOCK);
        double time_ns = (double)tsc_delta * 1000.0 / tsc_mhz;
        double freq_ghz = time_ns > 0.0 ? (double)adds / time_ns : 0.0;
        csv_write_quoted(out, mi.machine_id);
        fputc(',', out);
        csv_write_quoted(out, session);
        fputc(',', out);
        csv_write_quoted(out, timestamp);
        fputc(',', out);
        csv_write_quoted(out, phase);
        fprintf(out, ",%llu,%llu,%llu,%.6f,%.6f,%.6f,%d\n", rep, adds,
                (unsigned long long)tsc_delta, tsc_mhz, time_ns, freq_ghz, cpu);
    }

    if (out != stdout) fclose(out);
    return 0;
}
