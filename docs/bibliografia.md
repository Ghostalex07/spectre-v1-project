# Bibliografía y referencias

Fecha de consulta: **2026-12-02**. Solo se marca `VERIFICADA` lo que se ha
contrastado con una fuente local o con la página/PDF del editor. Las
afirmaciones que no tienen fuente primaria se recogen al final.

## Referencias

[1] P. Kocher, D. Genkin, D. Gruss, W. Haas, M. Hamburg, M. Lipp, S. Mangard,
T. Prescher, M. Schwarz y Y. Yarom, “Spectre Attacks: Exploiting Speculative
Execution”, *IEEE Symposium on Security and Privacy (S&P)*, 2019.
DOI: `10.1109/SP.2019.00002`. URL: <https://spectreattack.com/spectre.pdf>.
Copia local: `references/spectre.pdf`. **VERIFICADA**. Secciones consultadas:
§2.2 *Speculative Execution*, §3 *Bounds Check Bypass* y listados 1–2 del
ejemplo. Respalda el mecanismo de Spectre V1, el ejemplo de bounds check bypass
y Flush+Reload.

[2] Y. Yarom y K. Falkner, “FLUSH+RELOAD: A High Resolution, Low Noise, L3
Cache Side-Channel Attack”, *23rd USENIX Security Symposium*, 2014.
URL: <https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/yarom>.
**NO VERIFICADA: comprobar manualmente.** No se abrió la página en esta sesión;
se cita por la técnica de medida basada en `clflush` y recarga, pero falta
confirmar la sección concreta.

[3] Linux Kernel Documentation, “Spectre Side Channels”.
URL: <https://docs.kernel.org/admin-guide/hw-vuln/spectre.html>.
**NO VERIFICADA: comprobar manualmente.** No se abrió la página en esta sesión;
falta confirmar la sección sobre el estado
`/sys/devices/system/cpu/vulnerabilities/spectre_v1`.

[4] Linux Kernel Documentation, “Speculation”.
URL: <https://docs.kernel.org/staging/speculation.html>.
**NO VERIFICADA: comprobar manualmente.** No se abrió la página en esta sesión;
falta confirmar la sección exacta de `array_index_nospec()` y el enmascarado de
índices.

[5] Advanced Micro Devices, “Software Techniques for Managing Speculation on
AMD Processors”, revisión 3.8.22, 2022.
URL: <https://www.amd.com/content/dam/amd/en/documents/resources/software-techniques-for-managing-speculation.pdf>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el PDF en esta sesión;
falta confirmar las secciones V1-1 (LFENCE serializante) y V1-3 (enmascarado del
índice) y el bit de serialización por MSR.

[6] Intel, “Analysis of Speculative Execution Side Channels”, white paper.
URL: <https://www.intel.com/content/dam/www/public/us/en/documents/white-papers/analysis-of-speculative-execution-side-channels-white-paper.pdf>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el PDF en esta sesión;
falta confirmar la sección sobre LFENCE serializante en Intel y las
recomendaciones de mitigación.

[7] Advanced Micro Devices, “Software Optimization Guide for AMD Family 17h
Models 30h and Greater Processors”, publicación 56305, revisión 3.02, 2020.
URL: <https://docs.amd.com/v/u/en-US/56305_3.02_PUB>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el documento en esta
sesión; falta confirmar la sección de jerarquía de caché de Zen 2, L3 compartida
por CCX y latencia de L3.

[8] Advanced Micro Devices, “Software Optimization Guide for AMD Family 19h
Processors”, publicación 56665, revisión 3.00, 2020.
URL: <https://docs.amd.com/v/u/en-US/56665_3.00_PUB>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el documento en esta
sesión; falta confirmar la sección de jerarquía de caché de Zen 3, L3 por CCX y
la referencia de L1d de 4–5 ciclos para enteros.

[9] Advanced Micro Devices, “AMD64 Architecture Programmer’s Manual, Volume 2:
System Programming”, publicación 24593, revisión 3.46, 2026.
URL: <https://docs.amd.com/v/u/en-US/24593_3.46_APM_Vol2>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el documento en esta
sesión; falta confirmar la sección sobre el TSC como contador de referencia.

[10] P. Kocher, “Spectre Mitigations in Microsoft’s C/C++ Compiler”, 2018.
URL: <https://www.paulkocher.com/doc/MicrosoftCompilerSpectreMitigation.html>.
Copia local: `references/spectre.txt`. **VERIFICADA**. Secciones consultadas:
párrafos sobre LFENCE (líneas 13–17) y sobre el coste del 59,4 % en SHA-256 y la
fragilidad de la instrumentación selectiva (líneas 19–28). Respalda el coste y
las limitaciones de LFENCE y la fragilidad de la instrumentación selectiva.

[11] P0928R1, “Mitigating Spectre v1 Attacks in C++”, 2020.
URL: <https://wg21.link/p0928r1>. Copia local: `references/p0928r1.pdf`.
**VERIFICADA**. Secciones consultadas: *Mitigation via an attribute* y
*Alternative solution: fine-grained SLH*. Respalda las alternativas de
mitigación en C++, incluido el enmascarado/SLH.

[12] Y. Zhu, W. Huang y Y. Xiong, “Place Protections at the Right Place:
Targeted Hardening for Cryptographic Code against Spectre v1”, *USENIX
Security*, 2025.
URL: <https://www.usenix.org/conference/usenixsecurity25/presentation/zhu-yiming>.
Copia local: `references/usenixsecurity25-zhu-yiming.pdf`. **VERIFICADA**.
Secciones consultadas: §1 *Introduction*, §4.1 *Threat Model and Notations*,
§6 *LightSLH* y §7 *Evaluation*. Respalda la idea de que la protección debe
colocarse donde el dato no confiable influye en el índice.

[13] Linux kernel, `arch/x86/kernel/cpu/amd.c`, función de inicialización de
AMD que activa `MSR_AMD64_DE_CFG_LFENCE_SERIALIZE_BIT` y
`X86_FEATURE_LFENCE_RDTSC` cuando el procesador lo soporta.
URL: <https://github.com/torvalds/linux/blob/master/arch/x86/kernel/cpu/amd.c>.
**NO VERIFICADA: comprobar manualmente.** No se abrió el archivo en esta sesión;
falta confirmar la función y las líneas exactas. No se afirma un número de MSR
distinto del símbolo del código.

## Afirmaciones sin fuente primaria

- **Tamaño exacto del TLB de cada CPU.** No se afirma. El límite de 6 MiB para
  la ventana de L3 es una precaución metodológica basada en que 12 MiB excede
  el alcance razonable del TLB con páginas de 4 KiB; el valor exacto queda
  `PENDIENTE: referencia`.
- **Resolución efectiva de ~10 ns del TSC en estas dos máquinas.** Es una
  observación experimental de este trabajo: el paso mínimo de `cycles` en E1
  calibración es 37 tics en el 4650G y 23 en el 5675U, que equivalen a 10,02 ns
  con las frecuencias TSC medidas. No se presenta como una propiedad universal
  de AMD.
- **Latencias absolutas de L1d/L2/L3/memoria.** Son medidas de este trabajo con
  pointer chasing; las cifras de las guías de AMD se usan solo como orden de
  magnitud y no se copian como resultados.
