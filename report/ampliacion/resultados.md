# Resultados de la ampliación

<!-- fase 1 -->
## Fase 1

Sesiones v2 válidas: 20261221-174101-e3v2, 20261221-174215-e3v2, 20261221-174328-e3v2.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2.png` y `e3_cost_64mib_v2.png`.

- Diferencia máxima absoluta v2-v1 a 4 KiB: 27.51 % (mediana de ciclos por iteración por condición; v1 agrupa las sesiones 20261125-141147 y 20261125-143804).
- 64 MiB, todas las predictibilidades, v2: LFENCE mediana 202.9 % (rango 10.4 a 836.6 %); máscara mediana 2.5 % (rango -10.6 a 10.2 %).
- 64 MiB e `inrange`, v2: LFENCE mediana 298.3 % (rango 16.7 a 836.6 %).

Conclusión: v2 confirma que el coste de LFENCE con 64 MiB es X % (mediana) y el de la máscara Y % (mediana); no se reproduce el efecto de primera medida de v1 hasta +162 %.

<!-- fin fase 1 -->
