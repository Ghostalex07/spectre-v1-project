/* E1 asociatividad: para cada nivel de caché se recorren en pointer chasing
 * cíclico N direcciones que comparten conjunto (separadas por tamaño/nivel
 * entre las vías supuestas). Si N cabe en las vías reales, todas aciertan;
 * al pasar a N+1 se expulsa una línea por vuelta y la latencia salta al
 * siguiente nivel. Así se detecta el número de vías por el salto. */
#include "common.h"

#include <errno.h>
#include <limits.h>
#include <sched.h>
#include <time.h>
#include <sys/mman.h>

#define DEFAULT_MAX_WAYS 32u
#define DEFAULT_HOPS 100000u
#define DEFAULT_REPS 10u
#define DEFAULT_WARMUP 10000u
#define ALIGN_2M (2u * 1024u * 1024u)

typedef struct {
    const char *name;
    size_t stride;
    int use_hugepage;
} assoc_level;

static volatile uintptr_t assoc_sink;

static int parse_ull(const char *s, unsigned long long *out) {
    if (!s || !*s) return -1;
    errno = 0;
    char *end = NULL;
    unsigned long long v = strtoull(s, &end, 10);
    if (errno || !end || *end) return -1;
    *out = v;
    return 0;
}

static long read_anon_hugepages_kb(void) {
    FILE *f = fopen("/proc/self/smaps_rollup", "r");
    if (!f) return -1;
    char line[256];
    long value = -1;
    while (fgets(line, sizeof line, f)) {
        if (sscanf(line, "AnonHugePages: %ld kB", &value) == 1) {
            fclose(f);
            return value;
        }
    }
    fclose(f);
    return -1;
}

__attribute__((noinline))
static uint64_t chase_measure(uint8_t *base, size_t stride, size_t ways,
                              size_t hops, size_t warmup) {
    for (size_t i = 0; i < ways; i++) {
        uintptr_t next = (uintptr_t)(base + ((i + 1) % ways) * stride);
        memcpy(base + i * stride, &next, sizeof next);
    }
    uintptr_t p = (uintptr_t)base;
    for (size_t i = 0; i < warmup; i++) {
        uintptr_t q;
        memcpy(&q, (const void *)p, sizeof q);
        p = q;
    }
    mfence();
    uint64_t t0 = rdtscp();
    for (size_t i = 0; i < hops; i++) {
        uintptr_t q;
        memcpy(&q, (const void *)p, sizeof q);
        p = q;
        __asm__ __volatile__("" : "+r"(p) :: "memory");
    }
    uint64_t t1 = rdtscp();
    assoc_sink = p;
    return t1 - t0;
}

static int run_level(FILE *out, const machine_info *mi, const assoc_level *lv,
                     const char *session, const char *ts, int cpu,
                     size_t max_ways, size_t hops, size_t reps,
                     size_t warmup) {
    size_t bytes = max_ways * lv->stride;
    if (bytes < 4096) bytes = 4096;
    if (lv->use_hugepage) {
        bytes = (bytes + ALIGN_2M - 1) & ~(ALIGN_2M - 1);
        if (bytes < ALIGN_2M) bytes = ALIGN_2M;
    }
    uint8_t *buffer = NULL;
    if (posix_memalign((void **)&buffer, ALIGN_2M, bytes) != 0 || !buffer) {
        fprintf(stderr, "error: no se pudo reservar %zu B para %s\n", bytes,
                lv->name);
        return 1;
    }

    const char *hugepage = "none";
    long anon_delta = 0;
    if (lv->use_hugepage) {
        long anon_before = read_anon_hugepages_kb();
        int rc = madvise(buffer, bytes, MADV_HUGEPAGE);
        /* Tocar páginas antes de medir: fuerza la asignación de las páginas
         * grandes si THP las concede. */
        for (size_t off = 0; off < bytes; off += 4096) buffer[off] = 0;
        long anon_after = read_anon_hugepages_kb();
        if (anon_before >= 0 && anon_after >= 0) anon_delta = anon_after - anon_before;
        else anon_delta = -1;
        hugepage = (rc == 0 && anon_delta > 0) ? "madvise" : "madvise-failed";
    }

    for (size_t ways = 1; ways <= max_ways; ways++) {
        for (size_t rep = 0; rep < reps; rep++) {
            uint64_t total = chase_measure(buffer, lv->stride, ways, hops,
                                           warmup);
            machine_info_write_prefix(out, mi);
            fprintf(out,
                    "%s,%s,%s,%zu,%zu,%zu,%zu,%llu,%.6f,%d,%s,%ld\n",
                    session, ts, lv->name, lv->stride, ways, hops, rep,
                    (unsigned long long)total,
                    (double)total / (double)hops, cpu, hugepage, anon_delta);
        }
    }
    free(buffer);
    return 0;
}

int main(int argc, char **argv) {
    const char *level = "all";
    const char *machine_id = NULL, *session_id = getenv("SESSION_ID");
    const char *out_path = NULL;
    unsigned long long max_ways = DEFAULT_MAX_WAYS;
    unsigned long long hops = DEFAULT_HOPS;
    unsigned long long reps = DEFAULT_REPS;
    unsigned long long warmup = DEFAULT_WARMUP;

    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--help") == 0) {
            printf("Uso: %s [--level L1|L2|L3|all] [--max-ways N] [--hops N] "
                   "[--reps N] [--warmup N] [--machine-id ID] "
                   "[--session-id ID] [--out FILE]\n", argv[0]);
            return 0;
        } else if (strcmp(argv[i], "--level") == 0 && i + 1 < argc) {
            level = argv[++i];
        } else if (strcmp(argv[i], "--max-ways") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &max_ways) || max_ways < 1 || max_ways > 64) {
                fprintf(stderr, "error: --max-ways debe estar entre 1 y 64\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--hops") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &hops) || hops < 1 || hops > 100000000ULL) {
                fprintf(stderr, "error: --hops fuera de rango\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--reps") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &reps) || reps < 1 || reps > 10000) {
                fprintf(stderr, "error: --reps fuera de rango\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--warmup") == 0 && i + 1 < argc) {
            if (parse_ull(argv[++i], &warmup) || warmup > 100000000ULL) {
                fprintf(stderr, "error: --warmup fuera de rango\n");
                return 2;
            }
        } else if (strcmp(argv[i], "--machine-id") == 0 && i + 1 < argc) {
            machine_id = argv[++i];
        } else if (strcmp(argv[i], "--session-id") == 0 && i + 1 < argc) {
            session_id = argv[++i];
        } else if (strcmp(argv[i], "--out") == 0 && i + 1 < argc) {
            out_path = argv[++i];
        } else {
            fprintf(stderr, "error: opción desconocida o incompleta: %s\n", argv[i]);
            return 2;
        }
    }

    const assoc_level levels[3] = {
        {"L1", 4096, 0},
        {"L2", 65536, 1},
        {"L3", 1048576, 1},
    };
    int selected[3] = {0, 0, 0};
    if (strcmp(level, "all") == 0) {
        selected[0] = selected[1] = selected[2] = 1;
    } else if (strcmp(level, "L1") == 0) {
        selected[0] = 1;
    } else if (strcmp(level, "L2") == 0) {
        selected[1] = 1;
    } else if (strcmp(level, "L3") == 0) {
        selected[2] = 1;
    } else {
        fprintf(stderr, "error: --level debe ser L1, L2, L3 o all\n");
        return 2;
    }

    FILE *out = stdout;
    if (out_path && strcmp(out_path, "-") != 0) {
        out = fopen(out_path, "w");
        if (!out) {
            fprintf(stderr, "error: no se pudo abrir %s: %s\n", out_path,
                    strerror(errno));
            return 1;
        }
    }

    machine_info mi;
    machine_info_init(&mi, machine_id);
    const char *session = (session_id && *session_id) ? session_id : "manual";
    char ts[32];
    time_t now = time(NULL);
    struct tm tm;
    gmtime_r(&now, &tm);
    strftime(ts, sizeof ts, "%Y-%m-%dT%H:%M:%SZ", &tm);
    int cpu = sched_getcpu();

    fputs("machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,"
          "session_id,timestamp,level,stride_bytes,ways,hops,repetition,"
          "total_cycles,cycles_per_load,pinned_cpu,hugepage,anon_hugepages_kb\n",
          out);
    int status = 0;
    for (int i = 0; i < 3 && status == 0; i++) {
        if (!selected[i]) continue;
        status = run_level(out, &mi, &levels[i], session, ts, cpu,
                           (size_t)max_ways, (size_t)hops, (size_t)reps,
                           (size_t)warmup);
    }
    if (out != stdout) fclose(out);
    return status;
}
