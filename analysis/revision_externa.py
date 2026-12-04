#!/usr/bin/env python3
"""Derivados para la revisión externa de la memoria.

Calcula, a partir de los CSV existentes y sin volver a medir:

  * el coste absoluto por iteración de la variante base y el tiempo añadido
    por cada mitigación (``e3_cost_absolute.csv``);
  * la diferencia de sobrecoste entre sesiones válidas para las condiciones
    de la Tabla 6 de la memoria (``e3_session_variability.csv``);
  * un resumen de las cifras nuevas citadas en el texto
    (``revision_summary.csv``): rango completo del barrido, comparación con
    la latencia de memoria, meseta de L3 en 1--3 MiB (con su conversión a
    ciclos de núcleo, la comparación entre máquinas y la desviación frente a
    la media documentada en el rango propio y en el común), coste de la
    máscara en ciclos de núcleo y semianchura relativa de los IC;
  * la meseta común de L3 calculada con ``summarize_plateau``
    (``e1_l3_plateau_common.csv``): mediana de las muestras crudas de la
    ventana 1--3 MiB de la sesión canónica, con IC bootstrap.

Todo se genera desde ``data/derived/e3_cross_machine.csv``,
``data/derived/e3_sweep_summary.csv``, ``data/derived/e1_l3_curve.csv``,
``data/derived/e1_hierarchy_plateaus.csv``, ``data/derived/tsc_resolution.csv``
y los CSV crudos de E1 jerárquico.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from common import (
    DATA_DIR,
    canonical_session,
    e1_hierarchy_paths,
    find_data_file,
    median,
    read_rows,
    to_float,
    to_int,
)
from plot_e1_hierarchy import (
    load_hierarchy,
    load_tsc_mhz,
    parse_cache_env,
    summarize_plateau,
)
from plot_e3_sweep import OBSOLETE_MASK_SESSIONS
from session_quality import valid_sessions

DERIVED_DIR = DATA_DIR / "derived"
# Medias documentadas de la L3 en las guías de AMD (§2.6.4).
DOC_L3_CYCLES = {"ryzen5pro4650g": 39.0, "ryzen5pro5675u": 46.0}
TABLE6_WORK = (0, 8, 64)
TABLE6_PRED = "inrange"
TABLE6_ARRAYS = (4096, 67108864)
# Ventana común de la comparación principal y parámetros del bootstrap: los
# mismos que usa `plot_e1_hierarchy.py` para el resto de mesetas.
L3_COMMON_LOW = 1 * 1024**2
L3_COMMON_HIGH = 3 * 1024**2
PLATEAU_N_BOOT = 5000
PLATEAU_SEED = 12345


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({name: row.get(name, "") for name in fieldnames})


def tsc_by_machine() -> dict[str, float]:
    values: dict[str, float] = {}
    for row in read_rows(DERIVED_DIR / "tsc_resolution.csv"):
        machine = row["machine_id"]
        if machine not in values and row.get("tsc_mhz"):
            values[machine] = to_float(row["tsc_mhz"])
    return values


def cost_absolute(rows: list[dict[str, str]], tsc: dict[str, float]) -> list[dict]:
    table: list[dict] = []
    for row in rows:
        mhz = tsc[row["machine_id"]]
        ns_per_cycle = 1000.0 / mhz  # ns = ciclos / (MHz / 1000)
        baseline = to_float(row["baseline_cycles"])
        variant = to_float(row["variant_cycles"])
        table.append(
            {
                "machine_id": row["machine_id"],
                "work_per_iter": row["work_per_iter"],
                "predictability_mode": row["predictability_mode"],
                "array_bytes": row["array_bytes"],
                "variant": row["variant"],
                "baseline_cycles": f"{baseline:.6f}",
                "variant_cycles": f"{variant:.6f}",
                "baseline_ns_per_iter": f"{baseline * ns_per_cycle:.4f}",
                "variant_ns_per_iter": f"{variant * ns_per_cycle:.4f}",
                "added_ns_per_iter": f"{(variant - baseline) * ns_per_cycle:.4f}",
                "overhead_pct": f"{to_float(row['overhead_pct']):.4f}",
                "ci_halfwidth_pp": f"{(to_float(row['ci_high']) - to_float(row['ci_low'])) / 2:.4f}",
                "tsc_mhz": f"{mhz:.4f}",
            }
        )
    return table


def session_variability() -> list[dict]:
    allowed = {
        machine: valid_sessions(machine, excluded={})
        for machine in ("ryzen5pro4650g", "ryzen5pro5675u")
    }
    grouped: dict[tuple, list[dict]] = {}
    for row in read_rows(DERIVED_DIR / "e3_sweep_summary.csv"):
        if row.get("scope") != "session":
            continue
        machine = row["machine_id"]
        session = row["session_id"]
        if session not in allowed.get(machine, set()):
            continue
        if row["variant"] == "mask" and session in OBSOLETE_MASK_SESSIONS:
            continue
        key = (
            machine,
            row["variant"],
            to_int(row["work_per_iter"]),
            row["predictability_mode"],
            to_int(row["array_bytes"]),
        )
        grouped.setdefault(key, []).append(row)

    table: list[dict] = []
    for key, rows in sorted(grouped.items()):
        machine, variant, work, pred, array_bytes = key
        if (
            work not in TABLE6_WORK
            or pred != TABLE6_PRED
            or array_bytes not in TABLE6_ARRAYS
        ):
            continue
        overheads = [to_float(row["overhead_pct"]) for row in rows]
        table.append(
            {
                "machine_id": machine,
                "variant": variant,
                "work_per_iter": work,
                "predictability_mode": pred,
                "array_bytes": array_bytes,
                "n_sessions": len(rows),
                "sessions": ", ".join(sorted(row["session_id"] for row in rows)),
                "overhead_min_pct": f"{min(overheads):.4f}",
                "overhead_max_pct": f"{max(overheads):.4f}",
                "overhead_diff_pp": f"{max(overheads) - min(overheads):.4f}",
            }
        )
    return table


def l3_plateau_common(machine: str) -> dict:
    """Meseta de L3 en 1--3 MiB con el método de ``summarize_plateau``.

    Usa las muestras crudas de la sesión canónica, igual que el resto de
    mesetas de E1 jerárquico, para que no convivan dos agregaciones distintas.
    """
    session = l3_session(machine)
    paths = e1_hierarchy_paths(machine, session_id=session)
    if not paths:
        raise ValueError(f"sin E1 jerárquico para {machine} en {session}")
    rows = load_hierarchy(paths[0])
    env_path = find_data_file(machine, f"env_{machine}.txt", session_id=session)
    cache = parse_cache_env(env_path) if env_path else {}
    tsc_mhz = load_tsc_mhz(machine, DATA_DIR, session)
    block = summarize_plateau(
        rows,
        "L3",
        cache.get("L3"),
        L3_COMMON_LOW,
        L3_COMMON_HIGH,
        PLATEAU_N_BOOT,
        PLATEAU_SEED,
    )
    ns = block["cycles_per_load"] * 1000.0 / tsc_mhz
    freq = core_freq_ghz(machine)
    block.update(
        {
            "machine_id": machine,
            "session_id": session,
            "tsc_mhz": tsc_mhz,
            "ns": ns,
            "core_freq_ghz": freq,
            "core_cycles": ns * freq,
        }
    )
    return block


def l3_plateau(machine: str) -> float:
    return l3_plateau_common(machine)["ns"]


def l3_session(machine: str) -> str:
    session = canonical_session(machine)
    if session:
        return session
    for row in read_rows(DERIVED_DIR / "e1_l3_curve.csv"):
        if row["machine_id"] == machine:
            return row["session_id"]
    raise ValueError(f"sin sesión canónica para {machine}")


def core_freq_ghz(machine: str) -> float:
    session = l3_session(machine)
    for row in read_rows(DERIVED_DIR / "e1_plateaus.csv"):
        if (
            row["machine_id"] == machine
            and row["session_id"] == session
            and row["level"] == "L3"
        ):
            return to_float(row["core_freq_ghz"])
    raise ValueError(f"sin frecuencia implícita para {machine}")


def own_range_cycles(machine: str) -> float:
    session = l3_session(machine)
    for row in read_rows(DERIVED_DIR / "e1_plateaus.csv"):
        if (
            row["machine_id"] == machine
            and row["session_id"] == session
            and row["level"] == "L3"
            and row["status"] == "ok"
        ):
            return to_float(row["core_cycles"])
    raise ValueError(f"sin meseta de L3 propia para {machine}")


def memory_latency(machine: str) -> float:
    for row in read_rows(DERIVED_DIR / "e1_hierarchy_plateaus.csv"):
        if row["machine_id"] == machine and row["level"] == "memoria":
            return to_float(row["ns"])
    raise ValueError(f"sin latencia de memoria para {machine}")


def summary(
    rows: list[dict[str, str]], cost: list[dict], tsc: dict[str, float]
) -> list[dict]:
    out: list[dict] = []

    def add(
        section: str, metric: str, machine: str, value: float, unit: str, note: str = ""
    ) -> None:
        out.append(
            {
                "section": section,
                "metric": metric,
                "machine_id": machine,
                "value": f"{value:.4f}",
                "unit": unit,
                "note": note,
            }
        )

    def size_label(array_bytes: int) -> str:
        if array_bytes >= 1024 * 1024:
            return f"{array_bytes // (1024 * 1024)} MiB"
        return f"{array_bytes // 1024} KiB"

    machines = sorted(tsc)
    plateaus = {machine: l3_plateau_common(machine) for machine in machines}
    core_freq = {machine: core_freq_ghz(machine) for machine in machines}
    own_cycles = {machine: own_range_cycles(machine) for machine in machines}

    for machine in machines:
        # Rango completo del barrido (64 condiciones) por variante.
        for variant in ("lfence", "mask"):
            subset = [
                row
                for row in rows
                if row["machine_id"] == machine and row["variant"] == variant
            ]
            low = min(subset, key=lambda row: to_float(row["overhead_pct"]))
            high = max(subset, key=lambda row: to_float(row["overhead_pct"]))
            note_high = (
                f"W={high['work_per_iter']}, {high['predictability_mode']}, "
                f"{size_label(to_int(high['array_bytes']))}"
            )
            note_low = (
                f"W={low['work_per_iter']}, {low['predictability_mode']}, "
                f"{size_label(to_int(low['array_bytes']))}"
            )
            add(
                "B11",
                f"{variant}_overhead_min",
                machine,
                to_float(low["overhead_pct"]),
                "%",
                note_low,
            )
            add(
                "B11",
                f"{variant}_overhead_max",
                machine,
                to_float(high["overhead_pct"]),
                "%",
                note_high,
            )

        # Coste absoluto de casos citados en 9.3.
        for work in (0, 8):
            for row in cost:
                if (
                    row["machine_id"] == machine
                    and to_int(row["work_per_iter"]) == work
                    and row["predictability_mode"] == "inrange"
                    and to_int(row["array_bytes"]) == 4096
                ):
                    if row["variant"] == "mask":
                        add(
                            "B9",
                            f"baseline_W{work}_4KiB",
                            machine,
                            to_float(row["baseline_ns_per_iter"]),
                            "ns/iter",
                            "variante base",
                        )
                        add(
                            "B9",
                            f"mask_added_W{work}_4KiB",
                            machine,
                            to_float(row["added_ns_per_iter"]),
                            "ns/iter",
                            "máscara",
                        )
                        add(
                            "B9",
                            f"mask_added_cycles_W{work}_4KiB",
                            machine,
                            to_float(row["added_ns_per_iter"]) * core_freq[machine],
                            "ciclos de núcleo",
                            "frecuencia implícita de E1",
                        )

        # LFENCE con W=0, inrange y 64 MiB frente a la latencia de memoria.
        for row in rows:
            if (
                row["machine_id"] == machine
                and row["variant"] == "lfence"
                and to_int(row["work_per_iter"]) == 0
                and row["predictability_mode"] == "inrange"
                and to_int(row["array_bytes"]) == 67108864
            ):
                ns = to_float(row["variant_cycles"]) * 1000.0 / tsc[machine]
                add(
                    "B10",
                    "lfence_W0_64MiB",
                    machine,
                    ns,
                    "ns/iter",
                    "LFENCE, un fallo por iteración",
                )
        add(
            "B10",
            "e1_memory_latency",
            machine,
            memory_latency(machine),
            "ns",
            "E1 jerárquico",
        )

        # Meseta de L3 en el mismo rango 1--3 MiB, con el método común.
        add(
            "B12",
            "l3_tsc_cycles_1_3MiB",
            machine,
            plateaus[machine]["cycles_per_load"],
            "ciclos TSC",
            "mediana de las muestras de la ventana 1--3 MiB",
        )
        add(
            "B12",
            "l3_tsc_ci_low",
            machine,
            plateaus[machine]["ci_low"],
            "ciclos TSC",
            "IC95 bootstrap de la meseta 1--3 MiB",
        )
        add(
            "B12",
            "l3_tsc_ci_high",
            machine,
            plateaus[machine]["ci_high"],
            "ciclos TSC",
            "IC95 bootstrap de la meseta 1--3 MiB",
        )
        add(
            "B12",
            "l3_plateau_1_3MiB",
            machine,
            plateaus[machine]["ns"],
            "ns",
            "mediana de las muestras de la ventana 1--3 MiB",
        )
        add(
            "B12",
            "l3_cycles_1_3MiB",
            machine,
            plateaus[machine]["core_cycles"],
            "ciclos de núcleo",
            "frecuencia implícita de E1",
        )
        # Comparación con la media documentada, en el rango propio y en el común.
        add(
            "B12",
            "l3_cycles_own_range",
            machine,
            own_cycles[machine],
            "ciclos de núcleo",
            "rango propio de la máquina",
        )
        add(
            "B12",
            "l3_doc_cycles",
            machine,
            DOC_L3_CYCLES[machine],
            "ciclos de núcleo",
            "media documentada (AMD, §2.6.4)",
        )
        add(
            "B12",
            "l3_vs_doc_own_range_pct",
            machine,
            (own_cycles[machine] / DOC_L3_CYCLES[machine] - 1.0) * 100.0,
            "%",
            "rango propio frente a la media documentada",
        )
        add(
            "B12",
            "l3_vs_doc_1_3MiB_pct",
            machine,
            (plateaus[machine]["core_cycles"] / DOC_L3_CYCLES[machine] - 1.0) * 100.0,
            "%",
            "rango común 1--3 MiB frente a la media documentada",
        )

        # Semianchura relativa del IC de la máscara con 64 MiB.
        relative: list[float] = []
        for row in rows:
            if (
                row["machine_id"] == machine
                and row["variant"] == "mask"
                and to_int(row["array_bytes"]) == 67108864
            ):
                baseline = to_float(row["baseline_cycles"])
                variant = to_float(row["variant_cycles"])
                halfwidth_pp = (
                    to_float(row["ci_high"]) - to_float(row["ci_low"])
                ) / 2.0
                relative.append(halfwidth_pp / 100.0 * baseline / variant * 100.0)
        add(
            "C16",
            "mask_ci_relative_min_64MiB",
            machine,
            min(relative),
            "%",
            "semianchura / tiempo de la máscara",
        )
        add(
            "C16",
            "mask_ci_relative_max_64MiB",
            machine,
            max(relative),
            "%",
            "semianchura / tiempo de la máscara",
        )

    # Comparación principal: misma ventana de 1--3 MiB en ambas máquinas.
    if "ryzen5pro5675u" in plateaus and "ryzen5pro4650g" in plateaus:
        ratio = (
            plateaus["ryzen5pro5675u"]["ns"] / plateaus["ryzen5pro4650g"]["ns"] - 1.0
        )
        add(
            "B12",
            "l3_ratio_5675u_vs_4650g_1_3MiB",
            "ryzen5pro5675u",
            ratio * 100.0,
            "%",
            "mismo rango 1--3 MiB",
        )

    return out


def revision_checks(rows: list[dict[str, str]], cost: list[dict]) -> list[dict]:
    """Cifras de la revisión 11: rangos, IC disjuntos y coste por W.

    La condición se identifica por máquina, W, predictibilidad y tamaño de
    array; hay 128 en total. Las 32 del 5675U con 64 MiB están afectadas por
    la reutilización de índices, así que quedan 96 no afectadas.
    """
    out: list[dict] = []

    def add(metric: str, machine: str, value: float, unit: str, note: str = "") -> None:
        out.append(
            {
                "section": "R11",
                "metric": metric,
                "machine_id": machine,
                "value": f"{value:.4f}",
                "unit": unit,
                "note": note,
            }
        )

    conditions = {
        (
            row["machine_id"],
            to_int(row["work_per_iter"]),
            row["predictability_mode"],
            to_int(row["array_bytes"]),
        )
        for row in rows
    }
    affected = {
        key for key in conditions if key[0] == "ryzen5pro5675u" and key[3] == 67108864
    }
    add("conditions_total", "-", float(len(conditions)), "condiciones", "")
    add(
        "conditions_unaffected",
        "-",
        float(len(conditions - affected)),
        "condiciones",
        "",
    )
    add(
        "conditions_affected", "-", float(len(affected)), "condiciones", "5675U, 64 MiB"
    )

    by_key: dict[tuple, dict[str, str]] = {}
    for row in rows:
        key = (
            row["machine_id"],
            to_int(row["work_per_iter"]),
            row["predictability_mode"],
            to_int(row["array_bytes"]),
            row["variant"],
        )
        by_key[key] = row

    unaffected_lfence = [
        row
        for row in rows
        if row["variant"] == "lfence"
        and (
            row["machine_id"],
            to_int(row["work_per_iter"]),
            row["predictability_mode"],
            to_int(row["array_bytes"]),
        )
        not in affected
    ]
    low = min(unaffected_lfence, key=lambda row: to_float(row["overhead_pct"]))
    high = max(unaffected_lfence, key=lambda row: to_float(row["overhead_pct"]))
    add(
        "lfence_unaffected_min",
        low["machine_id"],
        to_float(low["overhead_pct"]),
        "%",
        f"W={low['work_per_iter']}, {low['predictability_mode']}, "
        f"{to_int(low['array_bytes']) // 1024} KiB",
    )
    add(
        "lfence_unaffected_max",
        high["machine_id"],
        to_float(high["overhead_pct"]),
        "%",
        f"W={high['work_per_iter']}, {high['predictability_mode']}, "
        f"{to_int(high['array_bytes']) // 1024**2} MiB",
    )
    small = [
        row
        for row in unaffected_lfence
        if row["machine_id"] == "ryzen5pro5675u" and to_int(row["array_bytes"]) == 4096
    ]
    small_low = min(small, key=lambda row: to_float(row["overhead_pct"]))
    add(
        "lfence_unaffected_min_5675u_4KiB",
        "ryzen5pro5675u",
        to_float(small_low["overhead_pct"]),
        "%",
        f"W={small_low['work_per_iter']}, {small_low['predictability_mode']}",
    )

    disjoint = 0
    overlaps: list[tuple] = []
    for key, row in by_key.items():
        if row["variant"] != "lfence":
            continue
        mask = by_key[key[:-1] + ("mask",)]
        if to_float(row["ci_low"]) > to_float(mask["ci_high"]):
            disjoint += 1
        else:
            overlaps.append(key)
    add(
        "ci_disjoint",
        "-",
        float(disjoint),
        "condiciones",
        "ci_low de LFENCE > ci_high de máscara",
    )
    add("ci_overlap", "-", float(len(overlaps)), "condiciones", "")
    for machine, work, pred, array_bytes, _ in sorted(overlaps):
        add(
            "ci_overlap_condition",
            machine,
            float(work),
            "W",
            f"{pred}, {array_bytes // 1024**2} MiB",
        )

    # Coste absoluto de la máscara con inrange y 4 KiB para cada W.
    for work in (0, 1, 2, 4, 8, 16, 32, 64):
        for row in cost:
            if (
                to_int(row["work_per_iter"]) == work
                and row["predictability_mode"] == "inrange"
                and to_int(row["array_bytes"]) == 4096
                and row["variant"] == "mask"
            ):
                add(
                    "mask_added_ns_per_iter",
                    row["machine_id"],
                    to_float(row["added_ns_per_iter"]),
                    "ns/iter",
                    f"W={work}, inrange, 4 KiB",
                )

    l3_common = l3_plateau("ryzen5pro5675u")
    l3_own_ns = 12.26
    for row in read_rows(DERIVED_DIR / "e1_plateaus.csv"):
        if (
            row["machine_id"] == "ryzen5pro5675u"
            and row["level"] == "L3"
            and row["status"] == "ok"
            and row["session_id"] == l3_session("ryzen5pro5675u")
        ):
            l3_own_ns = to_float(row["ns"])
    add(
        "l3_5675u_own_range_ns",
        "ryzen5pro5675u",
        l3_own_ns,
        "ns",
        "ventana 4--6 MiB",
    )
    add(
        "l3_5675u_1_3_minus_own_pct",
        "ryzen5pro5675u",
        (l3_own_ns / l3_common - 1.0) * 100.0,
        "%",
        "4--6 MiB frente a 1--3 MiB",
    )

    print("verificación R11:")
    print(
        f"  condiciones: {len(conditions)} ({len(conditions - affected)} no afectadas, {len(affected)} afectadas)"
    )
    print(
        f"  LFENCE no afectado: {to_float(low['overhead_pct']):.4f} a {to_float(high['overhead_pct']):.4f} %"
    )
    print(f"  LFENCE mínimo 5675U 4 KiB: {to_float(small_low['overhead_pct']):.4f} %")
    print(
        f"  IC disjuntos: {disjoint} de {disjoint + len(overlaps)}; solapes: {len(overlaps)}"
    )
    for machine, work, pred, array_bytes, _ in sorted(overlaps):
        print(f"    solape: {machine}, W={work}, {pred}, {array_bytes // 1024**2} MiB")
    print(
        f"  L3 5675U 4--6 frente a 1--3 MiB: {l3_own_ns:.4f} frente a {l3_common:.4f} ns "
        f"({(l3_own_ns / l3_common - 1.0) * 100.0:.4f} %)"
    )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(DERIVED_DIR))
    args = parser.parse_args()
    derived = Path(args.data_dir)

    tsc = tsc_by_machine()
    rows = read_rows(derived / "e3_cross_machine.csv")
    cost = cost_absolute(rows, tsc)
    write_csv(
        derived / "e3_cost_absolute.csv",
        [
            "machine_id",
            "work_per_iter",
            "predictability_mode",
            "array_bytes",
            "variant",
            "baseline_cycles",
            "variant_cycles",
            "baseline_ns_per_iter",
            "variant_ns_per_iter",
            "added_ns_per_iter",
            "overhead_pct",
            "ci_halfwidth_pp",
            "tsc_mhz",
        ],
        cost,
    )
    variability = session_variability()
    write_csv(
        derived / "e3_session_variability.csv",
        [
            "machine_id",
            "variant",
            "work_per_iter",
            "predictability_mode",
            "array_bytes",
            "n_sessions",
            "sessions",
            "overhead_min_pct",
            "overhead_max_pct",
            "overhead_diff_pp",
        ],
        variability,
    )
    plateau_rows = []
    for machine in ("ryzen5pro4650g", "ryzen5pro5675u"):
        block = l3_plateau_common(machine)
        plateau_rows.append(
            {
                "machine_id": machine,
                "session_id": block["session_id"],
                "level": block["level"],
                "capacity_bytes": block.get("capacity_bytes", ""),
                "range_low_bytes": block.get("range_low_bytes", ""),
                "range_high_bytes": block.get("range_high_bytes", ""),
                "n_points": block.get("n_points", ""),
                "n_samples": block.get("n_samples", ""),
                "cycles_per_load": f"{block['cycles_per_load']:.6f}",
                "ci_low": f"{block['ci_low']:.6f}",
                "ci_high": f"{block['ci_high']:.6f}",
                "tsc_mhz": f"{block['tsc_mhz']:.4f}",
                "ns": f"{block['ns']:.6f}",
                "core_cycles": f"{block['core_cycles']:.6f}",
                "core_freq_ghz": f"{block['core_freq_ghz']:.6f}",
            }
        )
    write_csv(
        derived / "e1_l3_plateau_common.csv",
        [
            "machine_id",
            "session_id",
            "level",
            "capacity_bytes",
            "range_low_bytes",
            "range_high_bytes",
            "n_points",
            "n_samples",
            "cycles_per_load",
            "ci_low",
            "ci_high",
            "tsc_mhz",
            "ns",
            "core_cycles",
            "core_freq_ghz",
        ],
        plateau_rows,
    )
    write_csv(
        derived / "revision_summary.csv",
        ["section", "metric", "machine_id", "value", "unit", "note"],
        summary(rows, cost, tsc) + revision_checks(rows, cost),
    )
    print(f"escrito {derived / 'e3_cost_absolute.csv'}")
    print(f"escrito {derived / 'e3_session_variability.csv'}")
    print(f"escrito {derived / 'e1_l3_plateau_common.csv'}")
    print(f"escrito {derived / 'revision_summary.csv'}")


if __name__ == "__main__":
    main()
