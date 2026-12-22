# Reproducir el proyecto en Docker

El `Dockerfile` de la raíz monta un entorno Ubuntu 24.04 con compilador GCC, Clang y matplotlib. Sirve para **compilar y reejecutar los análisis sobre los datos guardados**; **no mide hardware** ni necesita `perf`, `sudo` ni acceso al portátil.

## Construir y ejecutar

```bash
docker build -t spectre-v1 .
docker run --rm spectre-v1
```

La construcción ejecuta `make`, `make test` y `make validate`. El contenedor, al arrancar, ejecuta [`scripts/reproduce_analysis.sh`](../scripts/reproduce_analysis.sh), que valida los CSV, regenera `report/ampliacion/dashboard.html` y vuelve a calcular los análisis de las fases 24–29 desde `data/` y `report/ampliacion/`.

## Si no hay Docker

Todos los comandos se pueden ejecutar directamente en la máquina local con las dependencias del `Dockerfile` (`gcc`, `make`, `python3`, `python3-matplotlib`, `clang` para las pruebas de SLH):

```bash
make
make test
make validate
bash scripts/reproduce_analysis.sh
```

Las medidas nuevas de hardware (E1, E2, E3, perf, SMT, etc.) no se reproducen dentro del contenedor: necesitan la CPU y los datos crudos ya están versionados en `data/`.

## Comprobación realizada

El `Dockerfile` se construyó y ejecutó en este repositorio con Docker 29.10.2:

- Imagen construida: `spectre-v1-amp3` (ubuntu:24.04 + `build-essential`, `clang`, `python3`, `python3-matplotlib`, `systemd`).
- Dentro del contenedor: `make && make test && make validate` → **121 tests OK (1 skip)**, validación OK (0 avisos).
- El paquete `systemd` es necesario porque `test_core_freq` invoca `systemd-detect-virt`.
- Después, `scripts/reproduce_analysis.sh` regenera el dashboard y los análisis de las fases 24–29 a partir de los datos guardados (no ejecuta medidas de hardware).
