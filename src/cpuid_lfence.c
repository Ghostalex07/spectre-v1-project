/* Lectura sin privilegios del bit "LFENCE always serializing".
 *
 * En x86-64, la hoja extendida 0x80000021 de CPUID devuelve en EAX[2] el bit
 * LFENCE_ALWAYS_SERIALIZING. Primero se comprueba con la hoja 0x80000000 que
 * esa hoja extendida existe; si no, se informa como no disponible y se sale
 * con 0, porque no es un error del programa.
 *
 * No usa MSR, /dev/cpu ni instrucciones privilegiadas.
 */
#include <cpuid.h>
#include <stdio.h>
#include <string.h>

#define EXTENDED_MAX_LEAF 0x80000000u
#define LFENCE_LEAF 0x80000021u

static void usage(const char *prog) {
    fprintf(stderr, "uso: %s [--help]\n", prog);
}

int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--help") == 0 || strcmp(argv[i], "-h") == 0) {
            usage(argv[0]);
            return 0;
        }
        usage(argv[0]);
        return 2;
    }

    unsigned int max_leaf, unused_b, unused_c, unused_d;
    __cpuid_count(EXTENDED_MAX_LEAF, 0, max_leaf, unused_b, unused_c,
                  unused_d);

    printf("cpuid_leaf_80000000_max: 0x%08x\n", max_leaf);
    if (max_leaf < LFENCE_LEAF) {
        printf("leaf_80000021_supported: no\n");
        printf("lfence_always_serializing: no-disponible\n");
        printf("LFENCE always serializing (EAX[2]): no disponible\n");
        return 0;
    }

    unsigned int eax, ebx, ecx, edx;
    __cpuid_count(LFENCE_LEAF, 0, eax, ebx, ecx, edx);
    int serializing = (eax >> 2) & 1u;
    printf("leaf_80000021_supported: yes\n");
    printf("eax_80000021: 0x%08x\n", eax);
    printf("ebx_80000021: 0x%08x\n", ebx);
    printf("ecx_80000021: 0x%08x\n", ecx);
    printf("edx_80000021: 0x%08x\n", edx);
    printf("lfence_always_serializing: %d\n", serializing);
    printf("LFENCE always serializing (EAX[2]): %s\n",
           serializing ? "si" : "no");
    return 0;
}
