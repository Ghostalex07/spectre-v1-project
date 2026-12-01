/* Estima la frecuencia del TSC sin privilegios.
 *
 * Lee rdtsc y CLOCK_MONOTONIC_RAW al principio y al final de un intervalo
 * conocido. No usa MSR, perf ni /dev/cpu. El resultado es una estimación:
 * el TSC puede no avanzar exactamente a la frecuencia nominal y el intervalo
 * incluye el coste de dormir y despertar.
 */
#include "common.h"

#include <errno.h>
#include <sched.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static inline uint64_t rdtsc_ordered(void) {
    uint32_t lo, hi;
    __asm__ __volatile__("lfence; rdtsc" : "=a"(lo), "=d"(hi) : : "memory");
    return ((uint64_t)hi << 32) | lo;
}

static void sleep_ms(long ms) {
    struct timespec req;
    req.tv_sec = ms / 1000;
    req.tv_nsec = (ms % 1000) * 1000000L;
    while (nanosleep(&req, &req) != 0 && errno == EINTR) {
    }
}

static void usage(const char *prog) {
    fprintf(stderr,
            "uso: %s [--machine-id ID] [--reps N] [--interval-ms N] "
            "[--out FILE]\n",
            prog);
}

int main(int argc, char **argv) {
    const char *machine_id = NULL;
    const char *out_path = "tsc_freq.csv";
    long reps = 20;
    long interval_ms = 1000;

    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--machine-id") == 0 && i + 1 < argc) {
            machine_id = argv[++i];
        } else if (strcmp(argv[i], "--reps") == 0 && i + 1 < argc) {
            reps = strtol(argv[++i], NULL, 10);
        } else if (strcmp(argv[i], "--interval-ms") == 0 && i + 1 < argc) {
            interval_ms = strtol(argv[++i], NULL, 10);
        } else if (strcmp(argv[i], "--out") == 0 && i + 1 < argc) {
            out_path = argv[++i];
        } else if (strcmp(argv[i], "--help") == 0 || strcmp(argv[i], "-h") == 0) {
            usage(argv[0]);
            return 0;
        } else {
            usage(argv[0]);
            return 2;
        }
    }
    if (reps <= 0 || interval_ms <= 0) {
        fprintf(stderr, "reps e interval-ms deben ser positivos\n");
        return 2;
    }

    machine_info mi;
    machine_info_init(&mi, machine_id);

    FILE *out = fopen(out_path, "w");
    if (!out) {
        perror(out_path);
        return 1;
    }
    fputs("machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,"
          "repetition,interval_ms,wall_ns,tsc_delta,tsc_mhz,cpu_pinned\n",
          out);

    for (long rep = 0; rep < reps; rep++) {
        struct timespec start, end;
        if (clock_gettime(CLOCK_MONOTONIC_RAW, &start) != 0) {
            perror("clock_gettime");
            fclose(out);
            return 1;
        }
        uint64_t t0 = rdtsc_ordered();
        sleep_ms(interval_ms);
        uint64_t t1 = rdtsc_ordered();
        if (clock_gettime(CLOCK_MONOTONIC_RAW, &end) != 0) {
            perror("clock_gettime");
            fclose(out);
            return 1;
        }

        int64_t wall_ns = (int64_t)(end.tv_sec - start.tv_sec) * 1000000000LL +
                          (int64_t)(end.tv_nsec - start.tv_nsec);
        uint64_t delta = t1 - t0;
        double mhz = wall_ns > 0 ? (double)delta * 1000.0 / (double)wall_ns : 0.0;
        int cpu = sched_getcpu();

        machine_info_write_prefix(out, &mi);
        fprintf(out, "%ld,%ld,%lld,%llu,%.6f,%d\n", rep, interval_ms,
                (long long)wall_ns, (unsigned long long)delta, mhz, cpu);
    }

    if (fclose(out) != 0) {
        perror(out_path);
        return 1;
    }
    fprintf(stderr, "[tsc_freq] escrito %s (%ld repeticiones)\n", out_path, reps);
    return 0;
}
