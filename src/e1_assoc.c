/* E1 asociatividad: mide si N direcciones que comparten conjunto de caché
 * conviven en él. Para L1 basta la misma página (offset fijo cada 4 KiB);
 * para L2/L3 se usan páginas grandes con madvise y strides de 64 KiB / 1 MiB. */
#include "common.h"

#include <errno.h>
#include <limits.h>
#include <sched.h>
#include <strings.h>
#include <time.h>
#include <sys/mman.h>

#define DEFAULT_REPS 100
#define DEFAULT_MAXWAYS 20

static int parse_ull(const char *s, unsigned long long *out) {
    if (!s || !*s) return -1;
    errno = 0; char *end = NULL;
    unsigned long long v = strtoull(s, &end, 10);
    if (errno || !end || *end) return -1;
    *out = v; return 0;
}

int main(int argc, char **argv) {
    const char *level = "L1", *machine_id = NULL, *session_id = getenv("SESSION_ID"), *out_path = NULL;
    unsigned long long reps = DEFAULT_REPS, maxways = DEFAULT_MAXWAYS;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--help")) {
            printf("Uso: %s --level L1|L2|L3 [--max-ways N] [--reps N] [--out FILE]\n", argv[0]);
            return 0;
        } else if (!strcmp(argv[i], "--level") && i + 1 < argc) level = argv[++i];
        else if (!strcmp(argv[i], "--max-ways") && i + 1 < argc) {
            if (parse_ull(argv[++i], &maxways) || maxways < 1 || maxways > 64) { fprintf(stderr, "max-ways invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--reps") && i + 1 < argc) {
            if (parse_ull(argv[++i], &reps) || reps == 0 || reps > INT_MAX) { fprintf(stderr, "reps invalido\n"); return 2; }
        } else if (!strcmp(argv[i], "--machine-id") && i + 1 < argc) machine_id = argv[++i];
        else if (!strcmp(argv[i], "--session-id") && i + 1 < argc) session_id = argv[++i];
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) out_path = argv[++i];
        else { fprintf(stderr, "opcion desconocida: %s\n", argv[i]); return 2; }
    }
    size_t stride;
    if (!strcmp(level, "L1")) stride = 4096;
    else if (!strcmp(level, "L2")) stride = 65536;
    else if (!strcmp(level, "L3")) stride = 1048576;
    else { fprintf(stderr, "level invalido\n"); return 2; }
    size_t raw = stride * (size_t)(maxways + 2) + (2u * 1024u * 1024u);
    uint8_t *map = mmap(NULL, raw, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (map == MAP_FAILED) { perror("mmap"); return 1; }
    uintptr_t aligned = ((uintptr_t)map + (2u * 1024u * 1024u - 1)) & ~(uintptr_t)(2u * 1024u * 1024u - 1);
    size_t huge_bytes = stride * (size_t)(maxways + 2);
    if (madvise((void *)aligned, huge_bytes, MADV_HUGEPAGE) != 0) {
        /* no es fatal: se sigue sin pagina grande */
    }
    uint8_t *base = (uint8_t *)aligned;
    for (size_t i = 0; i < huge_bytes; i += 4096) base[i] = (uint8_t)i;
    const char *session = (session_id && *session_id) ? session_id : "manual";
    FILE *out = stdout;
    if (out_path && strcmp(out_path, "-")) {
        out = fopen(out_path, "w");
        if (!out) { perror("fopen"); munmap(map, raw); return 1; }
    }
    machine_info mi; machine_info_init(&mi, machine_id);
    char ts[32]; time_t now = time(NULL); struct tm tm;
    gmtime_r(&now, &tm); strftime(ts, sizeof ts, "%Y-%m-%dT%H:%M:%SZ", &tm);
    int cpu = sched_getcpu();
    fputs("machine_id,cpu,family,model,stepping,microcode,kernel,gcc,flags,"
          "session_id,timestamp,level,stride_bytes,ways,repetition,probe_cycles,pinned_cpu\n", out);
    for (size_t n = 1; n <= (size_t)maxways; n++) {
        uint8_t *cand = base;
        for (unsigned long long r = 0; r < reps; r++) {
            for (size_t i = 0; i < n; i++) {
                volatile uint8_t v = base[i * stride];
                (void)v;
            }
            __asm__ __volatile__("mfence" ::: "memory");
            uint64_t t0 = rdtscp();
            volatile uint8_t v = cand[0];
            __asm__ __volatile__("" : : "r"(v) : "memory");
            uint64_t t1 = rdtscp();
            machine_info_write_prefix(out, &mi);
            fprintf(out, "%s,%s,%s,%zu,%zu,%llu,%llu,%d\n",
                    session, ts, level, stride, n, r, (unsigned long long)(t1 - t0), cpu);
        }
    }
    if (out != stdout) fclose(out);
    munmap(map, raw);
    return 0;
}
