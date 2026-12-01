# Resumen de resultados — Spectre V1

> Documento generado por `analysis/summarize_results.py` a partir de
> `data/derived/compare_machines.csv`. No se edita a mano: los números
> salen de los CSV de la campaña.

## Cobertura

- Entradas de máquina incluidas: **2**.
- Microarquitecturas distintas: **2**.

## Equipos

| máquina | CPU | familia/modelo/stepping | microcódigo | kernel | GCC |
|---|---|---|---|---|---|
| `ryzen5pro4650g` | AMD Ryzen 5 PRO 4650G with Radeon Graphics | 23/96/1 | 0x8600106 | 7.2.15-76070215-generic | 11.4.0 |
| `ryzen5pro5675u` | AMD Ryzen 5 PRO 5675U with Radeon Graphics | 25/80/0 | 0xa500014 | 6.8.0-149-generic | 11.4.0 |

## E1 — calibración de caché

| máquina | umbral (ciclos) | hit mediana [IC95] | miss mediana [IC95] |
|---|---:|---:|---:|
| `ryzen5pro4650g` | 222 | 74.00 [74.00, 74.00] | 481.00 [481.00, 481.00] |
| `ryzen5pro5675u` | 138 | 46.00 [46.00, 46.00] | 276.00 [276.00, 276.00] |

El umbral es el valle entre los dos modos de esta máquina. No se copia de
otro equipo. El IC95 es el bootstrap de la mediana; p5–p95 queda en el CSV
como medida de dispersión.

## E3 — sobrecoste

La comparación de E3 se hace condición a condición en
[`report/e3_cross_machine.md`](../report/e3_cross_machine.md): mismo `W`,
predictibilidad, fracción fuera de rango y tamaño de array. No se incluye
aquí un agregado de todas las combinaciones ni se mezcla con el E3 legacy.

## Lectura rápida

- E1 y E3 se consultan por separado; E3 no se reduce a un único porcentaje por máquina.

La eficacia de seguridad se argumenta con el ensamblador, el modelo y la
literatura, no con una tasa de recuperación. La discusión de significancia,
causas microarquitectónicas y resultados negativos va en el informe, con
los intervalos y el tamaño de muestra delante.

## Reproducir

```bash
python3 analysis/compare_machines.py
python3 analysis/summarize_results.py
```

## Límites

El alcance y lo que no se puede afirmar están en
[`docs/limitations.md`](../docs/limitations.md).
