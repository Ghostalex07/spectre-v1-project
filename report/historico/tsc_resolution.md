# Resolución efectiva del TSC

El paso mínimo se obtiene como máximo común divisor de las diferencias
entre valores distintos de `cycles` en E1 calibración y en E1
temporizador. Un paso de ~10 ns significa que la mediana de un acierto
queda cuantizada y no debe interpretarse como latencia exacta de L1d.

| máquina | sesión | fuente | valores | paso ciclos | TSC MHz | paso ns | estado |
|---|---|---|---:|---:|---:|---:|---|
| `ryzen5pro4650g` | `20261201-180834` | calibracion | 20000 | 37 | 3693.04 | 10.02 | ok |
| `ryzen5pro4650g` | `20261201-180834` | timer | 300000 | 37 | 3693.04 | 10.02 | ok |
| `ryzen5pro4650g` | `20261201-183440` | calibracion | 20000 | 37 | 3693.04 | 10.02 | ok |
| `ryzen5pro4650g` | `20261201-183440` | timer | 300000 | 37 | 3693.04 | 10.02 | ok |
| `ryzen5pro5675u` | `root` | calibracion | 20000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261124-200944` | calibracion | 20000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261124-200944` | timer | 300000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-084943` | calibracion | 20000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-084943` | timer | 300000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-141147` | calibracion | 20000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-141147` | timer | 300000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-143804` | calibracion | 20000 | 23 | 2295.68 | 10.02 | ok |
| `ryzen5pro5675u` | `20261125-143804` | timer | 300000 | 23 | 2295.68 | 10.02 | ok |
