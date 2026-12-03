# Bibliografía y referencias

Fecha de consulta: **2026-12-03**. Solo se marca `VERIFICADA` lo que se ha
contrastado con una fuente local o con la página/PDF del editor. Las
afirmaciones que no tienen fuente primaria se recogen al final.

## Referencias

[1] P. Kocher, D. Genkin, D. Gruss, W. Haas, M. Hamburg, M. Lipp, S. Mangard,
T. Prescher, M. Schwarz y Y. Yarom, “Spectre Attacks: Exploiting Speculative
Execution”, *IEEE Symposium on Security and Privacy (S&P)*, 2019.
DOI: `10.1109/SP.2019.00002`. URL: <https://spectreattack.com/spectre.pdf>.
Copia local: `references/spectre.pdf`. **VERIFICADA**. Secciones: §2.2
*Speculative Execution*, §3 *Bounds Check Bypass* y listados 1–2. Respalda el
mecanismo de Spectre V1 y el ejemplo de bounds check bypass.

[2] Y. Yarom y K. Falkner, “FLUSH+RELOAD: A High Resolution, Low Noise, L3
Cache Side-Channel Attack”, *23rd USENIX Security Symposium*, San Diego,
agosto de 2014, pp. 719–732. ISBN 978-1-931971-15-7.
URL: <https://www.usenix.org/node/184416>. **VERIFICADA**. Respalda la técnica
de medida basada en `clflush` y recarga.

[3] Linux Kernel Documentation, “Spectre Side Channels”.
URL: <https://docs.kernel.org/6.16/admin-guide/hw-vuln/spectre.html>.
**VERIFICADA**. Respalda los valores posibles de
`/sys/devices/system/cpu/vulnerabilities/spectre_v1`, incluido
«Mitigation: usercopy/swapgs barriers and __user pointer sanitization», que es
el de ambas máquinas. Para V1, el kernel aplica protecciones caso a caso:
acotado de índices con macros `nospec` en código auditado y barreras `LFENCE`
en `copy_from_user` y en la entrada por `swapgs`. El propio documento advierte
que estas protecciones no garantizan cubrir todos los vectores de V1.

[4] Linux Kernel Documentation, “Speculation”.
URL: <https://docs.kernel.org/staging/speculation.html>.
**VERIFICADA**. Respalda `array_index_nospec()` y el ejemplo de comprobación de
límites: el índice se acota a `[0, size)` durante la especulación.

[5] Advanced Micro Devices, “Software Techniques for Managing Speculation on
AMD Processors”, revisión **1.24.18**, febrero de 2018, PID **90343-A**.
**VERIFICADA**. Mitigación **G-2**: el bit 1 del MSR `C001_1029` hace que
`LFENCE` sea serializante de dispatch. Mitigación **V1-3**: enmascarado del
índice con dependencia de datos. El portal actual de AMD lista este documento
como **70586**.

[6] Intel, “Bounds Check Bypass / CVE-2017-5753 / INTEL-SA-00088”.
URL: <https://intel.com/content/www/us/en/develop/articles/software-security-guidance/advisory-guidance/bounds-check-bypass.html>.
**VERIFICADA**. Respalda `LFENCE` como barrera entre la comprobación y el acceso
y el recorte del índice con AND/SBB.

[7] Advanced Micro Devices, “Software Optimization Guide for AMD Family 17h
Models 30h and Greater Processors”, publicación 56305, revisión 3.00, agosto
de 2019.
URL: <https://kib.kiev.ua/x86docs/AMD/Optimization/56305_3.00_Software%20Optimization%20Guide%20for%20AMD%20Family%2017h%20Models%2030h%20and%20Greater%20Processors.pdf>.
**VERIFICADA**. §2.6.2 y §2.12: L1d de 4 ciclos para enteros con
direccionamiento simple y 5 para direccionamiento complejo. §2.6.3: L2 no menos
de 12 ciclos. §2.6.4: L3 con una media de 39 ciclos, compartida por 4 núcleos
de un complejo de CPU, de 4 o 16 MiB según el SoC. §2.7.2: L2 DTLB de 2048
entradas.

[8] Advanced Micro Devices, “Software Optimization Guide for AMD EPYC 7003
Processors”, publicación 56665, revisión 3.00, noviembre de 2020. El catálogo
de AMD también lo lista como «Family 19h». URL consultada:
<https://kib.kiev.ua/x86docs/AMD/Optimization/56665_3.00_Software%20Optimization%20Guide%20for%20AMD%20EPYC%E2%84%A2%207003%20Processors.pdf>.
**VERIFICADA** (contenido). §2.6.2: L1d de 4 ciclos para enteros con
direccionamiento simple y 5 para direccionamiento complejo. §2.6.3: L2 no menos
de 12 ciclos. §2.6.4: L3 con una media de 46 ciclos, compartida por los ocho
núcleos de un CCX. §2.7.2: L2 DTLB de 2048 entradas para páginas de 4 KiB y
2 MiB.

[9] P. Kocher, “Spectre Mitigations in Microsoft’s C/C++ Compiler”, 2018.
URL: <https://www.paulkocher.com/doc/MicrosoftCompilerSpectreMitigation.html>.
Copia local: `references/spectre.txt`. **VERIFICADA**. Líneas 13–17: uso de
`LFENCE`; líneas 19–28: coste del 59,4 % en SHA-256 y fragilidad de la
instrumentación selectiva.

[10] P0928R1, “Mitigating Spectre v1 Attacks in C++”, 2020.
URL: <https://wg21.link/p0928r1>. Copia local: `references/p0928r1.pdf`.
**VERIFICADA**. Secciones *Mitigation via an attribute* y *Alternative
solution: fine-grained SLH*. Respalda las alternativas de mitigación en C++,
incluido el enmascarado/SLH.

[11] Y. Zhu, W. Huang y Y. Xiong, “Place Protections at the Right Place:
Targeted Hardening for Cryptographic Code against Spectre v1”, *USENIX
Security*, 2025.
URL: <https://www.usenix.org/conference/usenixsecurity25/presentation/zhu-yiming>.
Copia local: `references/usenixsecurity25-zhu-yiming.pdf`. **VERIFICADA**.
Secciones §1, §4.1, §6 y §7. Respalda la idea de que la protección debe
colocarse donde el dato no confiable influye en el índice.

[12] Linux kernel, “x86/cpu/AMD: Make LFENCE a serializing instruction”,
parche de Tom Lendacky, enero de 2018, commit
`e4d0e84e490790798691aaa0f2e598637f1867ec`.
URL: <https://lkml.iu.edu/hypermail/linux/kernel/1801.1/01016.html>.
**VERIFICADA**. Activa el bit 1 del MSR `0xC0011029` (DE_CFG) en `init_amd()`
de `arch/x86/kernel/cpu/amd.c`. En el parche original el bit se llamaba
`MSR_F10H_DECFG_LFENCE_SERIALIZE_BIT`; en versiones posteriores,
`MSR_AMD64_DE_CFG_LFENCE_SERIALIZE_BIT`.

[13] K. Phillips, «[PATCH v7 3/7] x86/cpu, kvm: Move the LFENCE_RDTSC /
LFENCE always serializing feature», *Linux Kernel Mailing List*, enero 2023.
URL: <https://lkml.iu.edu/hypermail/linux/kernel/2301.2/01235.html>.
**VERIFICADA** (consulta 2026-12-03). Respalda el bit CPUID
`Fn8000_0021_EAX[2]` «LFENCE always serializing»: si está presente,
`amd_init()` omite activar `DE_CFG[1]`.

[14] TechPowerUp, «AMD Ryzen 5 PRO 4650G», *CPU Database*.
URL: <https://techpowerup.com/cpu-specs/ryzen-5-pro-4650g.c2325>.
**VERIFICADA** (consulta 2026-12-03). Frecuencia base 3,7 GHz y turbo hasta
4,2 GHz; se usa como referencia secundaria para el argumento de plausibilidad
de L1d = 4 ciclos y para la coincidencia con la frecuencia TSC medida.

[15] TechPowerUp, «AMD Ryzen 5 PRO 5675U», *CPU Database*.
URL: <https://techpowerup.com/cpu-specs/ryzen-5-pro-5675u.c2776>.
**VERIFICADA** (consulta 2026-12-03). Frecuencia base 2,3 GHz y turbo hasta
4,3 GHz; se usa como referencia secundaria para el argumento de plausibilidad
de L1d = 4 ciclos y para la coincidencia con la frecuencia TSC medida.

## Afirmaciones sin fuente primaria

- **Tamaño exacto del TLB de cada CPU.** En Zen 3, la guía de EPYC 7003 indica
  un L2 DTLB de 2048 entradas para páginas de 4 KiB y 2 MiB [8] §2.7.2; con
  páginas de 4 KiB cubre 8 MiB, lo que respalda el límite de 6 MiB para la
  ventana de L3. La guía de Family 17h también documenta 2048 entradas para
  Zen 2 [7] §2.7.2; con páginas de 4 KiB cubre asimismo 8 MiB.
- **Resolución efectiva de ~10 ns del TSC en estas dos máquinas.** Es una
  observación experimental de este trabajo: el paso mínimo de `cycles` en E1
  calibración es 37 tics en el 4650G y 23 en el 5675U, que equivalen a 10,02 ns
  con las frecuencias TSC medidas. No se presenta como una propiedad universal
  de AMD.
- **Latencias absolutas de L1d/L2/L3/memoria.** Son medidas de este trabajo con
  pointer chasing; las cifras de las guías de AMD se usan solo como orden de
  magnitud y no se copian como resultados.
