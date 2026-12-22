/* E1 barrido de stride: encadena posiciones separadas `stride` bytes y mide
 * el coste por acceso. Si stride < línea de caché, varios nodos comparten
 * línea y el acceso siguiente acierta; al llegar al tamaño de línea cada
 * acceso visita una línea distinta. */
#include "common.h"

#include <errno.h>
#include <limits.h>
#include <sched.h>
#include <strings.h>
#include <time.h>

#define DEFAULT_STRIDE 64u
#define DEFAULT_ARRAY (64u * 1024u * 1024u)
#define DEFAULT_HOPS 2000000u
#define DEFAULT_REPS 10u
#define DEFAULT_SEED 4242u

static volatile uintptr_t sink;

static int parse_ull(const char *s, unsigned long long *out) {
    if (!s || !*s) return -1;
    errno = 0; char *end = NULL;
    unsigned long long v = strtoull(s, &end, 10);
    if (errno || !end || *end) return -1;
    *out = v; return 0;
}

static int parse_size(const char *s, size_t *out) {
    if (!s || !*s) return -1;
    errno = 0; char *end = NULL;
    unsigned long long v = strtoull(s, &end, 10);
    if (errno || end == s) return -1;
    unsigned long long mul = 1;
    if (*end) {
        if (!strcasecmp(end, "k") || !strcasecmp(end, "kib")) mul = 1024ULL;
        else if (!strcasecmp(end, "m") || !strcasecmp(end, "mib")) mul = 1024ULL * 1024ULL;
        else if (!strcasecmp(end, "g") || !strcasecmp(end, "gib")) mul = 1024ULL * 1024ULL * 1024ULL;
        else return -1;
    }
    if (v > (unsigned long long)SIZE_MAX / mul) return -1;
    *out = (size_t)(v * mul); return 0;
}

int main(int argc, char **argv) {
    const char *machine_id = NULL, *session_id = getenv("SESSION_ID"), *out_path = NULL;
    size_t array_bytes = DEFAULT_ARRAY;
    unsigned long long stride = DEFAULT_STRIDE, hops = DEFAULT_HOPS, reps = DEFAULT_REPS;
    unsigned long long seed = DEFAULT_SEED;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--help")) {
            printf("Uso: %s [--machine-id ID] [--session-id ID] [--array-bytes B] "
                   "[--stride N] [--hops N] [--reps N] [--seed N] [--out FILE]\n", argv[0]);
            return 0;
        } else if (!strcmp(argv[i], "--machine-id") && i + 1 < argc) machine_id = argv[++i];
        else if (!strcmp(argv[i], "--session-id") && i + 1 < argc) session_id = argv[++i];
        else if (!strcmp(argv[i], "--array-bytes") && i + 1 < argc) {
            if (parse_size(argv[++i], &array_bytes)) { fprintf(stderr, "array-bytes invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--stride") && i + 1 < argc) {
            if (parse_ull(argv[++i], &stride) || stride < 1 || stride > 4096) { fprintf(stderr, "stride invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--hops") && i + 1 < argc) {
            if (parse_ull(argv[++i], &hops) || hops == 0) { fprintf(stderr, "hops invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--reps") && i + 1 < argc) {
            if (parse_ull(argv[++i], &reps) || reps == 0 || reps > INT_MAX) { fprintf(stderr, "reps invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--seed") && i + 1 < argc) {
            if (parse_ull(argv[++i], &seed)) { fprintf(stderr, "seed invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--out") && i + 1 < argc) out_path = argv[++i];
        else { fprintf(stderr, "opcion desconocida: %s\n", argv[i]); return 2; }
    }
    if (stride < sizeof(uintptr_t) || stride > array_bytes ||
        array_bytes % stride != 0) {
        fprintf(stderr, "array-bytes debe ser multiplo de stride\n"); return 2;
    }
    uint8_t *buf = NULL;
    if (posix_memalign((void **)&buf, 4096, array_bytes) || !buf) {
        fprintf(stderr, "no se pudo reservar memoria\n"); return 1;
    }
    for (size_t i = 0; i < array_bytes; i++) buf[i] = (uint8_t)(i * 131u + 7u);
    size_t nodes = array_bytes / (size_t)stride;
    for (size_t i = 0; i < nodes; i++) {
        size_t next = (i + 1) % nodes;
        uintptr_t addr = (uintptr_t)(buf + next * (size_t)stride);
        memcpy(buf + i * (size_t)stride, &addr, sizeof addr);
    }
    const char *session = (session_id && *session_id) ? session_id : "manual";
    FILE *out = stdout;
    if (out_path && strcmp(out_path, "-")) {
        out = fopen(out_path, "w");
        if (!out) { fprintf(stderr, "no se pudo abrir %s\n", out_path); free(buf); return 1; }
    }
    machine_info mi; machine_info_init(&mi, machine_id);
    char ts[32]; time_t now = time(NULL); struct tm tm;
    gmtime_r(&now, &tm); strftime(ts, sizeof ts, "%Y-%m-%dT%H:%M:%SZ", &tm);
    int cpu = sched_getcpu();
    fputs("machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,"
          "session_id,array_bytes,stride_bytes,hops,repetition,total_cycles,"
          "cycles_per_access,seed,pinned_cpu\n", out);
    uintptr_t p = (uintptr_t)buf;
    /* calentamiento */
    for (size_t i = 0; i < 10000 && i < hops; i++) { uintptr_t q; memcpy(&q, (void *)p, sizeof q); p = q; sink ^= p; }
    for (unsigned long long r = 0; r < reps; r++) {
        p = (uintptr_t)buf;
        mfence();
        uint64_t t0 = rdtscp();
        for (unsigned long long h = 0; h < hops; h++) {
            uintptr_t q;
            memcpy(&q, (void *)p, sizeof q);
            p = q;
            __asm__ __volatile__("" : : "r"(p) : "memory");
        }
        uint64_t t1 = rdtscp();
        sink ^= p;
        uint64_t total = t1 - t0;
        machine_info_write_prefix(out, &mi);
        fprintf(out, "%s,%zu,%zu,%llu,%llu,%llu,%.4f,%llu,%d\n",
                session, array_bytes, (size_t)stride, hops, r, (unsigned long long)total,
                (double)total / (double)hops, seed, cpu);
    }
    if (out != stdout) fclose(out);
    free(buf);
    return 0;
}
