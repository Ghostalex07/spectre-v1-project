# Entorno reproducible para compilar y reejecutar análisis sobre los datos guardados.
# No ejecuta medidas de hardware ni requiere privilegios.
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential clang python3 python3-matplotlib systemd ca-certificates \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
COPY . .
RUN make && make test && make validate
CMD ["bash", "scripts/reproduce_analysis.sh"]
