CC ?= gcc
CFLAGS ?= -O2 -std=c11 -Wall -Wextra -Wno-unused-parameter
LDFLAGS ?=
BIN := bin

# Evita que GCC convierta el chequeo de límites en cmov. La variante base
# necesita un salto condicional real para que el predictor pueda fallar.
E2_CFLAGS := $(CFLAGS) -fno-if-conversion -fno-if-conversion2

# Los binarios de E3 usan las mismas flags que E2 para conservar el salto
# condicional, pero deben registrar exactamente esas flags en el CSV.
E3_CFLAGS := $(CFLAGS) -fno-if-conversion -fno-if-conversion2
E3_FLAGS_DEF := -DCOMPILE_FLAGS='"$(E3_CFLAGS)"'

# Guarda los flags usados en la columna flags de los CSV.
FLAGS_DEF := -DCOMPILE_FLAGS='"$(CFLAGS)"'

E2_TARGETS := $(BIN)/e2_baseline $(BIN)/e2_lfence $(BIN)/e2_mask
E2_O0_TARGETS := $(BIN)/e2_baseline_O0 $(BIN)/e2_lfence_O0 $(BIN)/e2_mask_O0
E3_TARGETS := $(BIN)/e3_baseline $(BIN)/e3_lfence $(BIN)/e3_mask
E3_SWEEP_TARGET := $(BIN)/e3_sweep
ASM_DIR := docs/asm

# Navegador para generar la presentación 16:9 desde el HTML.
CHROME ?= $(shell command -v google-chrome 2>/dev/null || command -v chromium 2>/dev/null || command -v chromium-browser 2>/dev/null || command -v brave-browser 2>/dev/null || echo google-chrome)
PRESENTACION_HTML := report/presentacion/presentacion.html
PRESENTACION_PDF := report/entrega/presentacion.pdf

# Control a -O0. No se usa para la comparación principal, pero sirve para
# comprobar que la vulnerabilidad no es un artefacto de la optimización.
E2_O0_CFLAGS := -O0 -std=c11 -Wall -Wextra -Wno-unused-parameter -fno-if-conversion -fno-if-conversion2
E2_O0_FLAGS_DEF := -DCOMPILE_FLAGS='"$(E2_O0_CFLAGS)"'

.PHONY: all clean smoke test asm simulate summary summary-e2 figures validate memoria presentacion entrega print-cflags slh ssv memoria-extendida

all: $(BIN)/e1_cache $(BIN)/e1_hierarchy $(BIN)/e1_timer $(BIN)/tsc_freq \
	$(BIN)/cpuid_lfence $(BIN)/core_freq $(BIN)/e1_stride $(BIN)/e1_assoc $(E2_TARGETS) $(E2_O0_TARGETS) \
	$(E3_TARGETS) $(E3_SWEEP_TARGET)

$(BIN):
	mkdir -p $(BIN)

$(BIN)/e1_cache: src/e1_cache.c src/common.h | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/e1_cache.c $(LDFLAGS)

$(BIN)/e1_hierarchy: src/e1_hierarchy.c src/common.h | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/e1_hierarchy.c $(LDFLAGS)

$(BIN)/e1_stride: src/e1_stride.c src/common.h | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/e1_stride.c $(LDFLAGS)

$(BIN)/e1_assoc: src/e1_assoc.c src/common.h | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/e1_assoc.c $(LDFLAGS)

$(BIN)/e1_timer: src/e1_timer.c src/common.h | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/e1_timer.c $(LDFLAGS)

$(BIN)/tsc_freq: src/tsc_freq.c src/common.h Makefile | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/tsc_freq.c $(LDFLAGS)

$(BIN)/cpuid_lfence: src/cpuid_lfence.c Makefile | $(BIN)
	$(CC) $(CFLAGS) -o $@ src/cpuid_lfence.c $(LDFLAGS)

$(BIN)/core_freq: src/core_freq.c src/common.h Makefile | $(BIN)
	$(CC) $(CFLAGS) $(FLAGS_DEF) -o $@ src/core_freq.c $(LDFLAGS)

print-cflags:
	@echo '$(CFLAGS)'

print-e3-cflags:
	@echo '$(E3_CFLAGS)'

$(BIN)/e2_baseline: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_CFLAGS) $(FLAGS_DEF) -DVARIANT_BASELINE -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e2_lfence: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_CFLAGS) $(FLAGS_DEF) -DVARIANT_LFENCE -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e2_mask: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_CFLAGS) $(FLAGS_DEF) -DVARIANT_MASK -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e2_baseline_O0: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_O0_CFLAGS) $(E2_O0_FLAGS_DEF) -DVARIANT_BASELINE -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e2_lfence_O0: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_O0_CFLAGS) $(E2_O0_FLAGS_DEF) -DVARIANT_LFENCE -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e2_mask_O0: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_O0_CFLAGS) $(E2_O0_FLAGS_DEF) -DVARIANT_MASK -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e3_baseline: src/e3_mitigations.c src/spectre.h src/common.h Makefile | $(BIN)
	$(CC) $(E3_CFLAGS) $(E3_FLAGS_DEF) -DVARIANT_BASELINE -o $@ src/e3_mitigations.c $(LDFLAGS)

$(BIN)/e3_lfence: src/e3_mitigations.c src/spectre.h src/common.h Makefile | $(BIN)
	$(CC) $(E3_CFLAGS) $(E3_FLAGS_DEF) -DVARIANT_LFENCE -o $@ src/e3_mitigations.c $(LDFLAGS)

$(BIN)/e3_mask: src/e3_mitigations.c src/spectre.h src/common.h Makefile | $(BIN)
	$(CC) $(E3_CFLAGS) $(E3_FLAGS_DEF) -DVARIANT_MASK -o $@ src/e3_mitigations.c $(LDFLAGS)

# Barrido de sensibilidad E3: contiene las tres variantes y las intercala por
# bloques. Se compila con los mismos flags que evitan el cmov en el chequeo.
$(BIN)/e3_sweep: src/e3_sweep.c src/common.h Makefile | $(BIN)
	$(CC) $(E3_CFLAGS) $(E3_FLAGS_DEF) -o $@ src/e3_sweep.c $(LDFLAGS)

# Variante SLH de Clang: mismo fuente, compilado con clang y
# -mspeculative-load-hardening. Se mantiene fuera de `all` para no depender
# de clang en el harness base.
SLH_CC ?= clang
SLH_CFLAGS := -O2 -std=c11 -Wall -Wextra -Wno-unused-parameter -mspeculative-load-hardening
SLH_FLAGS_DEF := -DCOMPILE_FLAGS='"$(SLH_CFLAGS)"'

$(BIN)/e2_slh: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(SLH_CC) $(SLH_CFLAGS) $(SLH_FLAGS_DEF) -DVARIANT_SLH -o $@ src/e2_spectre.c $(LDFLAGS)

$(BIN)/e3_sweep_slh: src/e3_sweep.c src/common.h Makefile | $(BIN)
	$(SLH_CC) $(SLH_CFLAGS) $(SLH_FLAGS_DEF) -DVARIANT_ONLY_SLH -o $@ src/e3_sweep.c $(LDFLAGS)

slh: $(BIN)/e2_slh $(BIN)/e3_sweep_slh

SSV_CFLAGS := $(CFLAGS)
SSV_FLAGS_DEF := -DCOMPILE_FLAGS='"$(SSV_CFLAGS)"'
$(BIN)/e2_ssv: src/e2_spectre.c src/spectre.h src/common.h | $(BIN)
	$(CC) $(E2_CFLAGS) $(FLAGS_DEF) -DVARIANT_SSV -o $@ src/e2_spectre.c $(LDFLAGS)
$(BIN)/e3_sweep_ssv: src/e3_sweep.c src/common.h Makefile | $(BIN)
	$(CC) $(E3_CFLAGS) $(E3_FLAGS_DEF) -DVARIANT_ONLY_SSV -o $@ src/e3_sweep.c $(LDFLAGS)
ssv: $(BIN)/e2_ssv $(BIN)/e3_sweep_ssv

# Desensamblado de referencia para revisar el chequeo de límites.
asm: all | $(BIN)
	mkdir -p $(ASM_DIR)
	objdump -d -Mintel $(BIN)/e3_sweep | sed 's/[[:space:]]*$$//' > $(ASM_DIR)/e3_sweep.asm
	objdump -d -Mintel $(BIN)/e3_baseline | sed 's/[[:space:]]*$$//' > $(ASM_DIR)/e3_baseline.asm
	objdump -d -Mintel $(BIN)/e3_lfence | sed 's/[[:space:]]*$$//' > $(ASM_DIR)/e3_lfence.asm
	objdump -d -Mintel $(BIN)/e3_mask | sed 's/[[:space:]]*$$//' > $(ASM_DIR)/e3_mask.asm
	@echo "desensamblado en $(ASM_DIR)/"

clean:
	rm -rf $(BIN)

smoke: all
	./scripts/smoke.sh

test: all
	python3 -m unittest discover -s tests -v

simulate:
	python3 analysis/simulate_spectre.py \
		--out data/simulation/spectre_model.csv \
		--figure figures/simulation_spectre.png

summary:
	python3 analysis/compare_machines.py
	python3 analysis/summarize_results.py

summary-e2:
	python3 analysis/compare_machines.py --with-e2
	python3 analysis/summarize_results.py --include-e2-hardware

figures:
	python3 analysis/regenerate.py

validate:
	python3 analysis/validate_data.py

memoria:
	cd report/latex && pdflatex -interaction=nonstopmode -halt-on-error memoria.tex
	cd report/latex && bibtex memoria
	cd report/latex && pdflatex -interaction=nonstopmode -halt-on-error memoria.tex
	cd report/latex && pdflatex -interaction=nonstopmode -halt-on-error memoria.tex
	@echo "PDF: report/latex/memoria.pdf"

presentacion:
	$(CHROME) --headless=new --no-sandbox --disable-gpu \
		--no-pdf-header-footer --print-to-pdf=$(PRESENTACION_PDF) \
		--no-margins "file://$(CURDIR)/$(PRESENTACION_HTML)"
	@echo "PDF: $(PRESENTACION_PDF)"

entrega:
	python3 analysis/build_entrega.py

memoria-extendida:
	cd report/memoria-extendida && pdflatex -interaction=nonstopmode -halt-on-error memoria-extendida.tex
	cd report/memoria-extendida && pdflatex -interaction=nonstopmode -halt-on-error memoria-extendida.tex
	cd report/memoria-extendida && pdflatex -interaction=nonstopmode -halt-on-error memoria-extendida.tex
	@echo "PDF: report/memoria-extendida/memoria-extendida.pdf"
