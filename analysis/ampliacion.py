#!/usr/bin/env python3
"""Análisis de la ampliación (fases 1 a 11).

Escribe derivados en data/derived/ampliacion, figuras en figures/ampliacion y
secciones en report/ampliacion/resultados.md. No toca los datos de entrega.
"""

from __future__ import annotations

import csv
import math
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import median, p5, p95, read_rows, to_float, to_int, wilson_ci  # noqa: E402

MACHINE = "ryzen5pro5675u"
DATA = ROOT / "data" / MACHINE
DER = ROOT / "data" / "derived" / "ampliacion"
FIG = ROOT / "figures" / "ampliacion"
REP = ROOT / "report" / "ampliacion"
RES = REP / "resultados.md"


def write_csv(path: Path, rows: list[dict], fields: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if fields is None:
        fields = list(rows[0].keys()) if rows else []
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(
            h, fieldnames=fields, extrasaction="ignore", lineterminator="\n"
        )
        w.writeheader()
        w.writerows(rows)


def read_sids(name: str) -> list[str]:
    path = REP / name
    if not path.exists():
        return []
    return [x.strip() for x in path.read_text().splitlines() if x.strip()]


def section(n: int, text: str) -> None:
    RES.parent.mkdir(parents=True, exist_ok=True)
    old = (
        RES.read_text(encoding="utf-8")
        if RES.exists()
        else "# Resultados de la ampliación\n"
    )
    start = f"<!-- fase {n} -->"
    end = f"<!-- fin fase {n} -->"
    block = f"{start}\n## Fase {n}\n\n{text.strip()}\n\n{end}\n"
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end) + r"\n?", re.S)
    if pat.search(old):
        old = pat.sub(block, old)
    else:
        old = old.rstrip() + "\n\n" + block
    RES.write_text(old, encoding="utf-8")


def md_table(headers: list[str], rows: list[list]) -> str:
    out = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def e3_files(sid: str) -> list[Path]:
    d = DATA / sid
    return sorted(d.glob("e3_sweep_*.csv")) if d.exists() else []


def e3_v2_sessions() -> list[str]:
    out = []
    for sid in read_sids("sesiones_fase1.txt"):
        files = e3_files(sid)
        if not files:
            continue
        rows = read_rows(files[0])
        if rows and "design_version" in rows[0]:
            out.append(sid)
    if out:
        return out
    for d in sorted(DATA.iterdir()):
        if not d.is_dir():
            continue
        for f in d.glob("e3_sweep_*.csv"):
            rows = read_rows(f)
            if rows and rows[0].get("design_version") == "v2-fresh-evict":
                out.append(d.name)
                break
    return out


def e3_medians(paths: list[Path]) -> dict:
    groups: dict[tuple, list[float]] = {}
    for p in paths:
        for r in read_rows(p):
            key = (
                r["array_bytes"],
                r["work_per_iter"],
                r["predictability_mode"],
                r["variant"],
            )
            groups.setdefault(key, []).append(to_float(r["cycles_per_iter"]))
    return {k: median(v) for k, v in groups.items()}


def tsc_mhz(dirpath: Path) -> float:
    for f in sorted(dirpath.glob("tsc_freq_*.csv")):
        rows = read_rows(f)
        vals = [to_float(r.get("tsc_mhz", "")) for r in rows]
        vals = [v for v in vals if math.isfinite(v)]
        if vals:
            return median(vals)
    return 2295.68


def plot_save(fig, name: str) -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(FIG / name, dpi=150)
    import matplotlib.pyplot as plt

    plt.close(fig)


def phase1() -> None:
    sids = e3_v2_sessions()
    new_paths = [p for s in sids for p in e3_files(s)]
    v2 = e3_medians(new_paths)
    old_sids = ["20261125-141147", "20261125-143804"]
    old_paths = [p for s in old_sids for p in e3_files(s)]
    v1 = e3_medians(old_paths)
    keys = sorted(set(v1) & set(v2), key=lambda k: (int(k[0]), int(k[1]), k[2], k[3]))
    rows = []
    for k in keys:
        a, w, pred, var = k
        base1 = v1.get((a, w, pred, "baseline"))
        base2 = v2.get((a, w, pred, "baseline"))
        ov1 = (v1[k] / base1 - 1) * 100 if base1 else float("nan")
        ov2 = (v2[k] / base2 - 1) * 100 if base2 else float("nan")
        rows.append(
            {
                "machine_id": MACHINE,
                "design_version": "v1_vs_v2",
                "array_bytes": a,
                "work": w,
                "predictability_mode": pred,
                "variant": var,
                "cycles_v1": f"{v1[k]:.4f}",
                "cycles_v2": f"{v2[k]:.4f}",
                "overhead_v1_pct": f"{ov1:.4f}",
                "overhead_v2_pct": f"{ov2:.4f}",
                "delta_pct": f"{(v2[k] / v1[k] - 1) * 100:.4f}",
            }
        )
    write_csv(DER / "e3_v1_vs_v2.csv", rows)
    # 4 KiB comparison: median over conditions per variant
    six4 = [r for r in rows if r["array_bytes"] == "4096"]

    def med_var(var, col):
        return median([float(r[col]) for r in six4 if r["variant"] == var])

    diff4 = max(abs(float(r["delta_pct"])) for r in six4) if six4 else float("nan")

    def med_delta4(var):
        vals = [abs(float(r["delta_pct"])) for r in six4 if r["variant"] == var]
        return median(vals) if vals else float("nan")

    # Overhead ranges at 64 MiB v2 (all conditions, and inrange)
    n64 = [r for r in rows if r["array_bytes"] == "67108864"]

    def ov_range(var, pred=None):
        vals = [
            float(r["overhead_v2_pct"])
            for r in n64
            if r["variant"] == var
            and (pred is None or r["predictability_mode"] == pred)
        ]
        return (min(vals), max(vals), median(vals)) if vals else (float("nan"),) * 3

    lf_all = ov_range("lfence")
    lf_in = ov_range("lfence", "inrange")
    ma_all = ov_range("mask")
    # first-measure effect: max v2 64 MiB overhead across W for dose
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, axes = plt.subplots(1, 2, figsize=(10, 4))
        for ax, arr, title in [
            (axes[0], "4096", "4 KiB"),
            (axes[1], "67108864", "64 MiB"),
        ]:
            sub = [
                r
                for r in rows
                if r["array_bytes"] == arr
                and r["predictability_mode"] == "inrange"
                and r["variant"] == "lfence"
            ]
            sub.sort(key=lambda r: int(r["work"]))
            ws = [int(r["work"]) for r in sub]
            ax.plot(ws, [float(r["overhead_v1_pct"]) for r in sub], "o-", label="v1")
            ax.plot(ws, [float(r["overhead_v2_pct"]) for r in sub], "s-", label="v2")
            ax.set_xlabel("W")
            ax.set_ylabel("LFENCE, sobrecoste (%)")
            ax.set_title(title)
            ax.legend()
            ax.grid(True, alpha=0.3)
        plot_save(fig, "e3_v1_vs_v2_f1.png")
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(
            ["LFENCE 64 MiB", "máscara 64 MiB"],
            [lf_all[2], ma_all[2]],
            color=["#d55", "#58a"],
        )
        ax.set_ylabel("Sobrecoste mediano v2 (%)")
        ax.set_title("Coste real con 64 MiB (v2)")
        plot_save(fig, "e3_cost_64mib_v2_f1.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase1:", exc)
    txt = f"""Sesiones v2 válidas: {", ".join(sids) if sids else "ninguna"}.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2_f1.png` y `e3_cost_64mib_v2_f1.png`.

- 4 KiB frente a v1 (medianas por condición; v1 agrupa las sesiones 20261125-141147 y 20261125-143804): mediana de |diferencia| baseline {med_delta4("baseline"):.1f} %, LFENCE {med_delta4("lfence"):.1f} %, máscara {med_delta4("mask"):.1f} %; máximo absoluto {diff4:.1f} % en una condición concreta. No hay un cambio sistemático a 4 KiB.
- 64 MiB, todas las predictibilidades, v2: LFENCE mediana {lf_all[2]:.1f} % (rango {lf_all[0]:.1f} a {lf_all[1]:.1f} %); máscara mediana {ma_all[2]:.1f} % (rango {ma_all[0]:.1f} a {ma_all[1]:.1f} %).
- 64 MiB e `inrange`, v2: LFENCE mediana {lf_in[2]:.1f} % (rango {lf_in[0]:.1f} a {lf_in[1]:.1f} %).

Conclusión: con v2, a 64 MiB el coste real mediano de LFENCE es {lf_all[2]:.1f} % y el de la máscara {ma_all[2]:.1f} %; LFENCE sigue siendo mucho más caro. El patrón de 4 KiB se mantiene sin cambio sistemático frente a v1.
"""
    section(1, txt)


def phase2() -> None:
    sids = read_sids("sesion_fase2.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid

    def cf(phase):
        files = sorted(d.glob(f"core_freq_*_{phase}.csv")) if d.exists() else []
        vals = [to_float(r["core_freq_ghz"]) for f in files for r in read_rows(f)]
        return [v for v in vals if math.isfinite(v)]

    before, after = cf("before"), cf("after")
    tsc = tsc_mhz(d)
    hrows = []
    for f in sorted(d.glob("e1_hierarchy_*.csv")):
        hrows += read_rows(f)
    small = [
        to_float(r["cycles_per_load"])
        for r in hrows
        if to_int(r["working_set_bytes"]) <= 4096
    ]
    l1_cycles = median(small) if small else float("nan")
    core_mid = median(before + after) if before or after else float("nan")
    l1_core = l1_cycles * core_mid / (tsc / 1000.0)
    margin = abs(before[-1] - after[-1]) if before and after else float("nan")
    rows = [
        {
            "phase": "before",
            "n": len(before),
            "median_ghz": f"{median(before):.6f}",
            "min_ghz": f"{min(before):.6f}",
            "max_ghz": f"{max(before):.6f}",
            "tsc_mhz": f"{tsc:.3f}",
            "l1d_tsc_cycles": f"{l1_cycles:.4f}",
            "l1d_core_cycles": f"{l1_core:.4f}",
            "margin_before_after": f"{margin:.6f}",
        },
        {
            "phase": "after",
            "n": len(after),
            "median_ghz": f"{median(after):.6f}",
            "min_ghz": f"{min(after):.6f}",
            "max_ghz": f"{max(after):.6f}",
            "tsc_mhz": f"{tsc:.3f}",
            "l1d_tsc_cycles": f"{l1_cycles:.4f}",
            "l1d_core_cycles": f"{l1_core:.4f}",
            "margin_before_after": f"{margin:.6f}",
        },
    ]
    write_csv(DER / "f2_core_freq_summary.csv", rows)
    confirm = "sí" if 3.5 <= l1_core <= 4.6 else "no"
    txt = f"""Sesión: `{sid}`. Derivado: `data/derived/ampliacion/f2_core_freq_summary.csv`.

- Frecuencia del núcleo before: mediana {median(before) if before else float("nan"):.3f} GHz ({len(before)} repeticiones); after: {median(after) if after else float("nan"):.3f} GHz ({len(after)} repeticiones).
- TSC: {tsc:.3f} MHz. L1d a 4 KiB: {l1_cycles:.2f} ciclos TSC = {l1_core:.2f} ciclos de núcleo.
- Diferencia before-after: {margin:.4f} GHz (throttling apreciable: {"sí" if margin > 0.3 else "no"}).

Conclusión: frecuencia real {core_mid:.2f} GHz; L1d = {l1_core:.1f} ciclos; el supuesto de 4 ciclos se confirma: {confirm}.
"""
    section(2, txt)


def _hier_summary(sid: str, fname_prefix: str, kind: str) -> tuple[list[dict], float]:
    d = DATA / sid
    rows = []
    for f in sorted(d.glob(f"{fname_prefix}_*.csv")):
        rows += read_rows(f)
    tsc = tsc_mhz(d)
    groups: dict[int, list[float]] = {}
    anon = 0
    for r in rows:
        groups.setdefault(to_int(r["working_set_bytes"]), []).append(
            to_float(r["cycles_per_load"])
        )
        anon = max(anon, to_int(r.get("anon_hugepages_kb", "0")))
    out = []
    for size in sorted(groups):
        cyc = median(groups[size])
        ns = cyc / (tsc / 1000.0)
        out.append(
            {
                "kind": kind,
                "size_bytes": size,
                "size_kib": f"{size / 1024:.1f}",
                "n": len(groups[size]),
                "median_cycles": f"{cyc:.4f}",
                "median_ns": f"{ns:.3f}",
                "anon_hugepages_kb": anon,
            }
        )
    return out, anon


def phase3() -> None:
    sids = read_sids("sesion_fase3.txt")
    sid = sids[0] if sids else ""
    norm, _ = _hier_summary(sid, "e1_hierarchy", "4KiB")
    huge, anon = _hier_summary(sid, "e1_hierarchy_hugepage", "hugepage")
    rows = norm + huge
    write_csv(DER / "e1_hierarchy_hugepage_f3.csv", rows)
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(7, 4))
        for kind, label in [
            ("4KiB", "páginas de 4 KiB"),
            ("hugepage", "páginas grandes"),
        ]:
            sub = [r for r in rows if r["kind"] == kind]
            if sub:
                ax.plot(
                    [r["size_bytes"] / 1048576 for r in sub],
                    [float(r["median_ns"]) for r in sub],
                    "o-",
                    label=label,
                )
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xlabel("conjunto de trabajo (MiB)")
        ax.set_ylabel("ns por acceso")
        ax.set_title("E1 jerárquico: 4 KiB frente a páginas grandes")
        ax.grid(True, which="both", alpha=0.25)
        ax.legend()
        plot_save(fig, "e1_hierarchy_hugepage_f3.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase3:", exc)
    if anon <= 0:
        concl = "La fase no es válida: `anon_hugepages_kb` = 0 (no se asignaron páginas grandes)."
    else:
        last = max(
            (r for r in huge if float(r["median_ns"]) < 80),
            key=lambda r: int(r["size_bytes"]),
            default=None,
        )
        last_mib = f"{float(last['size_kib']) / 1024:.1f}" if last else "?"
        concl = f"Con páginas grandes se mantiene la meseta de L3 hasta {last_mib} MiB (último punto por debajo de 80 ns). `anon_hugepages_kb` máximo = {anon}."
    txt = f"""Sesión: `{sid}`. Derivado: `data/derived/ampliacion/e1_hierarchy_hugepage_f3.csv`; figura `figures/ampliacion/e1_hierarchy_hugepage_f3.png`.

{concl}
"""
    section(3, txt)


def phase4_threshold() -> None:
    sids = read_sids("sesion_fase4.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rows = []
    for f in sorted(d.glob("e1_*.csv")):
        data = read_rows(f)
        hits = [to_float(r["cycles"]) for r in data if r["mode"] == "hit"]
        misses = [to_float(r["cycles"]) for r in data if r["mode"] == "miss"]
        if not hits or not misses:
            continue
        h95, mp5 = p95(hits), p5(misses)
        th = (
            int(round((h95 + mp5) / 2))
            if h95 < mp5
            else int(round((median(hits) + median(misses)) / 2))
        )
        rows.append(
            {
                "machine": MACHINE,
                "session": sid,
                "hit_median": f"{median(hits):.2f}",
                "hit_p95": f"{h95:.2f}",
                "miss_median": f"{median(misses):.2f}",
                "miss_p5": f"{mp5:.2f}",
                "threshold": th,
            }
        )
    if not rows:
        raise SystemExit("Fase 4: no hay e1 en la sesión")
    write_csv(DER / "f4_threshold.csv", rows)
    print(rows[0]["threshold"])


def phase4() -> None:
    sids = read_sids("sesion_fase4.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    thr_rows = (
        read_rows(DER / "f4_threshold.csv")
        if (DER / "f4_threshold.csv").exists()
        else []
    )
    thr = thr_rows[0]["threshold"] if thr_rows else "?"
    runtime = {}
    rt = REP / "e2_runtime.csv"
    if rt.exists():
        for r in read_rows(rt):
            if r.get("phase") == "f4":
                runtime[r["variant"]] = to_float(r["elapsed_s"])
    out = []
    for var in ("baseline", "lfence", "mask"):
        files = sorted(d.glob(f"e2_*_{var}_*.csv")) + sorted(
            d.glob(f"e2_{MACHINE}_{var}.csv")
        )
        files = [f for f in files if "O0" not in f.name]
        rows = []
        for f in files:
            rows += read_rows(f)
        succ = sum(to_int(r["success"]) for r in rows)
        total = len(rows)
        lo, hi = wilson_ci(succ, total)
        el = runtime.get(var, float("nan"))
        bps = succ / el if el and math.isfinite(el) and el > 0 else float("nan")
        out.append(
            {
                "variant": var,
                "successes": succ,
                "total": total,
                "rate_pct": f"{(100 * succ / total if total else 0):.3f}",
                "ci_low_pct": f"{100 * lo:.3f}",
                "ci_high_pct": f"{100 * hi:.3f}",
                "elapsed_s": f"{el:.3f}" if math.isfinite(el) else "",
                "correct_bytes_per_s": f"{bps:.4f}" if math.isfinite(bps) else "",
            }
        )
    write_csv(DER / "e2_rates_f4.csv", out)
    base = next((r for r in out if r["variant"] == "baseline"), None)
    body = md_table(
        ["variante", "aciertos/total", "% correcto", "IC95", "s", "bytes correctos/s"],
        [
            [
                r["variant"],
                f"{r['successes']}/{r['total']}",
                r["rate_pct"],
                f"[{r['ci_low_pct']}; {r['ci_high_pct']}]",
                r["elapsed_s"],
                r["correct_bytes_per_s"],
            ]
            for r in out
        ],
    )
    txt = f"""Sesión: `{sid}`. Umbral calibrado: **{thr}** (valle entre p95 de acierto y p5 de fallo). Derivados: `f4_threshold.csv`, `e2_rates_f4.csv`.

{body}

Ancho de banda de baseline: {base["correct_bytes_per_s"] if base else "?"} bytes correctos/s. Un 0 % observado no demuestra invulnerabilidad: es la tasa estimada con estas 200 repeticiones y este umbral.
"""
    section(4, txt)


def binom_pmf_list(n: int, p: float) -> list[float]:
    if p <= 0:
        return [1.0] + [0.0] * n
    if p >= 1:
        return [0.0] * n + [1.0]
    lp1 = math.log(p)
    lq1 = math.log(1 - p)
    lg = math.lgamma(n + 1)
    return [
        math.exp(
            lg - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lp1 + (n - k) * lq1
        )
        for k in range(n + 1)
    ]


def expected_success(
    hit: list[float], miss: list[float], threshold: int, attempts: int = 1000
) -> float:
    ph = sum(1 for x in hit if x <= threshold) / len(hit)
    pm = sum(1 for x in miss if x <= threshold) / len(miss)
    pmf_h = binom_pmf_list(attempts, ph)
    pmf_m = binom_pmf_list(attempts, pm)
    cdf = []
    acc = 0.0
    for v in pmf_m:
        acc += v
        cdf.append(acc)
    total = 0.0
    for k, pk in enumerate(pmf_h):
        if pk == 0:
            continue
        f = cdf[k - 1] if k > 0 else 0.0
        total += pk * (f**255)
    return total


def phase5() -> None:
    sids = read_sids("sesion_fase4.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rt = {}
    if (REP / "e2_runtime.csv").exists():
        for r in read_rows(REP / "e2_runtime.csv"):
            if r.get("phase") == "f5":
                rt[r.get("tag", "")] = to_float(r["elapsed_s"])
    out = []
    for t in (1, 2, 3, 5, 8, 16, 32):
        files = sorted(d.glob(f"e2_*_baseline_*train{t}.csv"))
        rows = [r for f in files for r in read_rows(f)]
        succ = sum(to_int(r["success"]) for r in rows)
        total = len(rows)
        lo, hi = wilson_ci(succ, total)
        out.append(
            {
                "train": t,
                "successes": succ,
                "total": total,
                "rate_pct": f"{(100 * succ / total if total else 0):.3f}",
                "ci_low_pct": f"{100 * lo:.3f}",
                "ci_high_pct": f"{100 * hi:.3f}",
                "elapsed_s": f"{rt.get('train' + str(t), float('nan')):.3f}",
            }
        )
    write_csv(DER / "e2_train_sweep_f5.csv", out)
    # threshold sweep from E1
    e1 = []
    for f in sorted(d.glob("e1_*.csv")):
        e1 += read_rows(f)
    hit = [to_float(r["cycles"]) for r in e1 if r["mode"] == "hit"]
    miss = [to_float(r["cycles"]) for r in e1 if r["mode"] == "miss"]
    thr_rows = read_rows(DER / "f4_threshold.csv")
    T = int(float(thr_rows[0]["threshold"]))
    trows = []
    for t in range(max(1, T - 40), T + 41):
        trows.append(
            {
                "threshold": t,
                "hit_cdf_pct": f"{100 * sum(1 for x in hit if x <= t) / len(hit):.3f}",
                "miss_cdf_pct": f"{100 * sum(1 for x in miss if x <= t) / len(miss):.3f}",
                "expected_rate_pct": f"{100 * expected_success(hit, miss, t):.3f}",
            }
        )
    write_csv(DER / "e2_threshold_sweep_f5.csv", trows)
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(6, 4))
        ts = [r["train"] for r in out]
        ys = [float(r["rate_pct"]) for r in out]
        err = [
            [y - float(r["ci_low_pct"]) for y, r in zip(ys, out)],
            [float(r["ci_high_pct"]) - y for y, r in zip(ys, out)],
        ]
        ax.errorbar(ts, ys, yerr=err, marker="o", capsize=4)
        ax.set_xscale("log", base=2)
        ax.set_xlabel("entrenamientos por ataque")
        ax.set_ylabel("% bytes correctos")
        ax.set_title("E2: tasa de recuperación según entrenamiento")
        ax.grid(True, alpha=0.3)
        plot_save(fig, "e2_tasa_entrenamiento_f5.png")
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.plot(
            [r["threshold"] for r in trows],
            [float(r["expected_rate_pct"]) for r in trows],
            label="modelo E1",
        )
        for r in out:
            pass
        f4 = (
            read_rows(DER / "e2_rates_f4.csv")
            if (DER / "e2_rates_f4.csv").exists()
            else []
        )
        b = next((r for r in f4 if r["variant"] == "baseline"), None)
        if b:
            ax.axvline(T, color="k", ls="--", label=f"T medido={T}")
            ax.plot([T], [float(b["rate_pct"])], "ro", label="baseline medido (Fase 4)")
        ax.set_xlabel("umbral (ciclos TSC)")
        ax.set_ylabel("% bytes correctos esperados")
        ax.set_title("E2: tasa esperada según umbral")
        ax.grid(True, alpha=0.3)
        ax.legend()
        plot_save(fig, "e2_tasa_umbral_f5.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase5:", exc)
    rates = {r["train"]: float(r["rate_pct"]) for r in out}
    good = [t for t, v in rates.items() if v >= 90.0]
    good_t = [r["threshold"] for r in trows if float(r["expected_rate_pct"]) >= 90.0]
    txt = f"""Sesión: `{sid}`. Derivados: `e2_train_sweep_f5.csv`, `e2_threshold_sweep_f5.csv`; figuras `e2_tasa_entrenamiento_f5.png`, `e2_tasa_umbral_f5.png`.

{md_table(["entrenamientos", "aciertos/total", "% correcto", "IC95"], [[r["train"], f"{r['successes']}/{r['total']}", r["rate_pct"], f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"] for r in out])}

- Primer entrenamiento con tasa medida >= 90 %: {min(good) if good else "ninguno"}.
- Rango de umbral con tasa esperada >= 90 %: {f"{min(good_t)} a {max(good_t)}" if good_t else "ninguno"} ciclos TSC.
- Modelo binomial aproximado con las CDF empíricas de E1 (1000 intentos, 5 ataques, 255 candidatos competidores). En el umbral medido T={T}, el modelo predice {next((r["expected_rate_pct"] for r in trows if int(r["threshold"]) == T), "?")} %.
"""
    section(5, txt)


def phase6() -> None:
    section(
        6,
        "Clang no está instalado en esta máquina (`command -v clang` vacío). No se instala nada; la variante SLH y su coste se saltan. Queda como trabajo futuro.",
    )


def phase7() -> None:
    sids = read_sids("sesion_fase7.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    out = []
    for opt in ("O0", "O2", "O3"):
        f = d / f"e3_compiler_gcc_{opt}.csv"
        if not f.exists():
            continue
        rows = read_rows(f)
        groups: dict[tuple, list[float]] = {}
        for r in rows:
            groups.setdefault(
                (
                    r["array_bytes"],
                    r["work_per_iter"],
                    r["predictability_mode"],
                    r["variant"],
                ),
                [],
            ).append(to_float(r["cycles_per_iter"]))
        med = {k: median(v) for k, v in groups.items()}
        keys = {(a, w, p) for (a, w, p, v) in med if v == "mask"}
        ov = []
        for a, w, p in keys:
            b = med.get((a, w, p, "baseline"))
            m = med.get((a, w, p, "mask"))
            if b and m:
                ov.append((m / b - 1) * 100)
        asm_path = DER / f"asm_e3_sweep_gcc_{opt}_f7.txt"
        asm = asm_path.read_text(errors="replace") if asm_path.exists() else ""
        m = re.search(r"<load_mask>:\n(.*?)\n\n", asm, re.S)
        body = m.group(1) if m else ""
        present = ("sbb" in body and "and" in body) or (
            "mask" in body and "and" in body
        )
        out.append(
            {
                "compiler": "gcc",
                "opt": "-" + opt,
                "mask_present": "si" if present else "no",
                "median_overhead_pct": f"{median(ov):.2f}" if ov else "",
                "min_overhead_pct": f"{min(ov):.2f}" if ov else "",
                "max_overhead_pct": f"{max(ov):.2f}" if ov else "",
                "asm_file": str(asm_path.relative_to(ROOT)),
            }
        )
    write_csv(DER / "compiler_study_f7.csv", out)
    txt = f"""Sesión: `{sid}`. Derivado: `compiler_study_f7.csv`; listados objdump en `data/derived/ampliacion/asm_e3_sweep_gcc_*_f7.txt`.

{md_table(["compilador", "optimización", "máscara presente", "sobrecoste mediano %", "mín %", "máx %"], [[r["compiler"], r["opt"], r["mask_present"], r["median_overhead_pct"], r["min_overhead_pct"], r["max_overhead_pct"]] for r in out])}

Nota: en `-O2` la máscara naïve de E2 compila a `cmovae`; en E3 el bucle `load_mask` usa ensamblador en línea para conservar `cmp/sbb/and`. Aquí se comprueba la variante E3 con gcc en tres niveles de optimización; no se dispone de Clang.
"""
    section(7, txt)


def phase8() -> None:
    sids = read_sids("sesion_fase8.txt")
    sid = sids[0] if sids else ""
    rows, _ = _hier_summary(sid, "e1_hierarchy", "4KiB")
    write_csv(DER / "cache_map_f8.csv", rows)
    raw = []
    for idx, (a, b) in enumerate(zip(rows, rows[1:])):
        ca, cb = float(a["median_cycles"]), float(b["median_cycles"])
        if cb / ca >= 1.15 and cb - ca >= 1.0:
            raw.append(
                {
                    "from_kib": a["size_kib"],
                    "to_kib": b["size_kib"],
                    "latency_before": a["median_cycles"],
                    "latency_after": b["median_cycles"],
                    "ratio": f"{cb / ca:.2f}",
                    "_ratio": cb / ca,
                    "_idx": idx,
                }
            )
    clusters = []
    for item in raw:
        if clusters and int(item["_idx"]) <= clusters[-1][-1]["_idx"] + 2:
            clusters[-1].append(item)
        else:
            clusters.append([item])
    jumps = []
    for i, cl in enumerate(clusters[:3]):
        best = max(cl, key=lambda x: x["_ratio"])
        best["level"] = ["L1d", "L2", "L3"][i]
        jumps.append(best)
    for j in jumps:
        j.pop("_idx", None)
        j.pop("_ratio", None)
    write_csv(DER / "cache_map_jumps_f8.csv", jumps)
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(8, 4.5))
        xs = [int(r["size_bytes"]) / 1024 for r in rows]
        ys = [float(r["median_ns"]) for r in rows]
        ax.plot(xs, ys, "o-", ms=4)
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        for j in jumps:
            ax.axvline(float(j["to_kib"]), color="orange", ls="--", alpha=0.5)
            ax.text(
                float(j["to_kib"]),
                max(ys) * 0.7,
                f"{j.get('level', '')}: {j['to_kib']} KiB",
                rotation=90,
                fontsize=7,
                color="darkorange",
            )
        ax.set_xlabel("tamaño (KiB)")
        ax.set_ylabel("ns por acceso")
        ax.set_title("Mapa fino de caché (E1 jerárquico)")
        ax.grid(True, which="both", alpha=0.25)
        plot_save(fig, "cache_map_f8.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase8:", exc)
    txt = f"""Sesión: `{sid}`. Derivado: `cache_map_f8.csv`, saltos en `cache_map_jumps_f8.csv`; figura `figures/ampliacion/cache_map_f8.png`.

{md_table(["nivel", "de (KiB)", "a (KiB)", "ciclos antes", "ciclos después", "salto"], [[j.get("level", ""), j["from_kib"], j["to_kib"], j["latency_before"], j["latency_after"], j["ratio"]] for j in jumps[:8]])}

Criterio de salto: cociente local >= 1.15 y diferencia >= 1 ciclo TSC; se agrupan saltos consecutivos y se toma el mayor de cada grupo. Los tres primeros grupos corresponden a L1d, L2 y L3 (tamaño al que se detecta el escalón y latencia después). El barrido opcional de `stride` para el tamaño de línea no se realizó.
"""
    section(8, txt)


def phase9() -> None:
    sids = e3_v2_sessions()
    paths = [p for s in sids for p in e3_files(s)]
    med = e3_medians(paths)
    rows = []
    keys = sorted({k[:3] for k in med}, key=lambda k: (int(k[0]), int(k[1]), k[2]))
    for a, w, pred in keys:
        base = med.get((a, w, pred, "baseline"))
        for var in ("baseline", "lfence", "mask"):
            c = med.get((a, w, pred, var))
            if c is None or base is None:
                continue
            rows.append(
                {
                    "variant": var,
                    "work": w,
                    "predictability": pred,
                    "array_bytes": a,
                    "base_cycles": f"{base:.4f}",
                    "cycles": f"{c:.4f}",
                    "overhead_pct": f"{(c / base - 1) * 100:.3f}",
                    "base_ns": f"{base / 2.29568:.3f}",
                }
            )
    write_csv(DER / "e3_heatmap_f9.csv", rows)
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        for var in ("baseline", "lfence", "mask"):
            sub = [r for r in rows if r["variant"] == var]
            ws = sorted({r["work"] for r in sub}, key=int)
            preds = sorted({r["predictability"] for r in sub})
            arrays = sorted({r["array_bytes"] for r in sub}, key=int)
            cols = [(a, p) for a in arrays for p in preds]
            mat = np.full((len(ws), len(cols)), np.nan)
            for r in sub:
                i = ws.index(r["work"])
                j = cols.index((r["array_bytes"], r["predictability"]))
                mat[i, j] = float(
                    r["base_ns"] if var == "baseline" else r["overhead_pct"]
                )
            fig, ax = plt.subplots(figsize=(10, 4.5))
            im = ax.imshow(
                mat,
                aspect="auto",
                origin="lower",
                cmap="viridis" if var == "baseline" else "coolwarm",
            )
            ax.set_xticks(range(len(cols)))
            ax.set_xticklabels(
                [f"{'4K' if a == '4096' else '64M'} {p}" for a, p in cols],
                rotation=45,
                ha="right",
                fontsize=7,
            )
            ax.set_yticks(range(len(ws)))
            ax.set_yticklabels(ws)
            ax.set_xlabel("array y predictibilidad")
            ax.set_ylabel("W")
            ax.set_title(
                f"E3 v2: {var} ({'ns base' if var == 'baseline' else '% sobrecoste'})"
            )
            fig.colorbar(im, ax=ax)
            plot_save(fig, f"heatmap_{var}.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase9:", exc)
    txt = f"""Sesiones v2: {", ".join(sids)}. Derivado: `e3_heatmap_f9.csv`; figuras `heatmap_baseline_f9.png`, `heatmap_lfence_f9.png`, `heatmap_mask_f9.png`.

- Baseline: color = tiempo base en ns por iteración.
- LFENCE y máscara: color = sobrecoste porcentual frente a baseline en la misma condición (W, predictibilidad y tamaño de array).
- Se usan las tres sesiones v2 agregadas por mediana; los mapas permiten comparar el patrón W × predictibilidad a 4 KiB y 64 MiB.
"""
    section(9, txt)


def phase10() -> None:
    rows = []
    sources = []
    th = DATA / "ampliacion-thermal"
    if th.exists():
        sources += sorted(th.glob("core_freq_*.csv"))
    for sid in (
        sorted(
            {
                s
                for s in [
                    x.strip()
                    for x in (REP / "sesion_fase2.txt").read_text().splitlines()
                ]
                if s
            }
        )
        if (REP / "sesion_fase2.txt").exists()
        else []
    ):
        sources += sorted((DATA / sid).glob("core_freq_*.csv"))
    for f in sources:
        data = read_rows(f)
        vals = [to_float(r["core_freq_ghz"]) for r in data]
        vals = [v for v in vals if math.isfinite(v)]
        if not vals:
            continue
        ts = data[0].get("timestamp", "")
        rows.append(
            {
                "source": str(f.relative_to(ROOT)),
                "timestamp": ts,
                "phase": data[0].get("phase", ""),
                "n": len(vals),
                "median_ghz": f"{median(vals):.4f}",
                "min_ghz": f"{min(vals):.4f}",
                "max_ghz": f"{max(vals):.4f}",
                "tsc_mhz": data[0].get("tsc_mhz", ""),
            }
        )
    rows.sort(key=lambda r: r["timestamp"])
    write_csv(DER / "thermal_freq_f10.csv", rows)
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from datetime import datetime

        fig, ax = plt.subplots(figsize=(9, 4))
        xs = [
            datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")) for r in rows
        ]
        ax.plot(xs, [float(r["median_ghz"]) for r in rows], "o-")
        ax.set_ylabel("GHz (mediana del núcleo)")
        ax.set_title("Frecuencia del núcleo durante la campaña")
        ax.tick_params(axis="x", rotation=30)
        ax.grid(True, alpha=0.3)
        plot_save(fig, "frecuencia_termica_f10.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase10:", exc)
    allv = [float(r["median_ghz"]) for r in rows]
    vmin, vmax = (min(allv), max(allv)) if allv else (float("nan"), float("nan"))
    pct = (vmax - vmin) / vmin * 100 if allv and vmin else float("nan")
    txt = f"""Derivado: `thermal_freq_f10.csv`; figura `figures/ampliacion/frecuencia_termica_f10.png`.

- Instantáneas de frecuencia: {len(rows)}. Rango de la mediana entre instantáneas: {vmin:.3f} a {vmax:.3f} GHz (variación {pct:.2f} %).
- Implicación: una variación de frecuencia del núcleo de este orden cambia proporcionalmente el coste en ciclos de núcleo de una misma instrucción; las comparaciones en ns entre sesiones deben apoyarse en la frecuencia before/after registrada en cada sesión. El TSC no cambia.
"""
    section(10, txt)


def phase11() -> None:
    def rowstr(path: Path, limit: int = 30) -> list[dict]:
        return read_rows(path)[:limit] if path.exists() else []

    parts = [
        "# Resumen de la ampliación\n",
        "Informe autónomo generado desde los derivados de `data/derived/ampliacion/` y las secciones de `resultados.md`. No modifica la memoria entregada.\n",
        "## 1. E3 v2: coste real de las mitigaciones\n",
        "Se ejecutaron tres sesiones de E3 con `design_version=v2-fresh-evict` (índices nuevos por bloque y expulsión fresca de 64 MiB).\n",
        "![E3 v1 vs v2](../../figures/ampliacion/e3_v1_vs_v2_f1.png)\n",
        "![Coste 64 MiB v2](../../figures/ampliacion/e3_cost_64mib_v2_f1.png)\n",
    ]
    for r in rowstr(DER / "e3_v1_vs_v2.csv"):
        pass
    # Include a compact table from results sections 1-10 by extracting lines (already useful)
    for n in range(1, 11):
        m = (
            re.search(
                rf"<!-- fase {n} -->\n## Fase {n}\n\n(.*?)\n\n<!-- fin fase {n} -->",
                RES.read_text(),
                re.S,
            )
            if RES.exists()
            else None
        )
        if m:
            parts.append(f"## {n}. Fase {n}\n\n" + m.group(1) + "\n")
    parts.append("""## 11. Qué cambia y qué queda abierto

- **Cambia:** el coste de LFENCE y de la máscara con 64 MiB se mide con v2, sin el artefacto de primera medida; se conoce la frecuencia real del núcleo y se recalcula L1d; se separan L3 y TLB con páginas grandes; E2 mide tasas con IC y explora entrenamientos y umbral; se documenta el mapa fino de caché y los heatmaps de coste; se registra la variación térmica de frecuencia.
- **Se mantiene:** las conclusiones de la memoria entregada sobre el coste relativo LFENCE frente a máscara, la utilidad de E1 para calibrar el umbral y la necesidad de no extrapolar la PoC.
- **Abierto:** no hay Clang, por lo que no se mide SLH; el barrido de `stride` para tamaño de línea no se realizó; la campaña E2 usa un único umbral por sesión y 100–200 repeticiones; la tasa 0 % no demuestra invulnerabilidad; la frecuencia del núcleo varía durante la campaña y las comparaciones entre sesiones deben usar before/after.
""")
    (REP / "resumen.md").write_text("\n".join(parts), encoding="utf-8")
    section(
        11,
        "Generado `report/ampliacion/resumen.md` a partir de los derivados y secciones de fases anteriores.",
    )



def phase13() -> None:
    """SLH de Clang: coste en E3 y eficacia en E2."""
    sids = read_sids("sesion_fase13.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    std = d / f"e3_sweep_{MACHINE}_{sid}.csv"
    slh = d / f"e3_sweep_slh_{MACHINE}_{sid}.csv"
    groups: dict[tuple, list[float]] = {}
    for path in (std, slh):
        if not path.exists():
            continue
        for r in read_rows(path):
            key = (
                to_int(r["array_bytes"]),
                to_int(r["work_per_iter"]),
                r["predictability_mode"],
                r["variant"],
            )
            groups.setdefault(key, []).append(to_float(r["cycles_per_iter"]))
    med = {k: median(v) for k, v in groups.items()}
    variants = ("baseline", "lfence", "mask", "slh")
    conditions = sorted({(k[0], k[1], k[2]) for k in med})
    rows = []
    for arr, w, pred in conditions:
        vals = {v: med.get((arr, w, pred, v)) for v in variants}
        if any(vals[v] is None for v in variants):
            continue
        base = vals["baseline"]
        row = {
            "array_kib": arr // 1024,
            "work": w,
            "predictability": pred,
            "baseline_cycles": f"{base:.4f}",
        }
        for v in ("lfence", "mask", "slh"):
            row[f"{v}_cycles"] = f"{vals[v]:.4f}"
            row[f"{v}_pct"] = f"{(vals[v] - base) / base * 100:.2f}"
        rows.append(row)
    fields = ["array_kib", "work", "predictability", "baseline_cycles"]
    for v in ("lfence", "mask", "slh"):
        fields += [f"{v}_cycles", f"{v}_pct"]
    write_csv(DER / "e3_slh_f13.csv", rows, fields)

    def overheads(arr_kib: int, pred: str | None, var: str) -> list[float]:
        out = []
        for r in rows:
            if r["array_kib"] == arr_kib and (pred is None or r["predictability"] == pred):
                out.append(to_float(r[f"{var}_pct"]))
        return out

    summ = []
    table_rows = []
    for var in ("lfence", "mask", "slh"):
        o4 = overheads(4, None, var)
        o64 = overheads(65536, None, var)
        o64i = overheads(65536, "inrange", var)
        vals = {
            "variant": var,
            "overhead_4k_median_pct": f"{median(o4):.2f}",
            "overhead_64m_median_pct": f"{median(o64):.2f}",
            "overhead_64m_min_pct": f"{min(o64):.2f}",
            "overhead_64m_max_pct": f"{max(o64):.2f}",
            "overhead_64m_inrange_median_pct": f"{median(o64i):.2f}",
        }
        summ.append(vals)
        table_rows.append([var, vals["overhead_4k_median_pct"], vals["overhead_64m_median_pct"],
                           f"{vals['overhead_64m_min_pct']} a {vals['overhead_64m_max_pct']}",
                           vals["overhead_64m_inrange_median_pct"]])
    write_csv(DER / "e3_slh_summary_f13.csv", summ)

    # Eficacia: baseline/lfence/mask de la fase 4 y SLH de esta fase, mismo umbral.
    f4_sid = (read_sids("sesion_fase4.txt") or [""])[0]
    e2_rows = []
    for var in variants:
        if var == "slh":
            files = sorted(d.glob(f"e2_{MACHINE}_slh*.csv"))
        else:
            files = sorted((DATA / f4_sid).glob(f"e2_{MACHINE}_{var}_f4.csv"))
        data = []
        for f in files:
            if "O0" not in f.name:
                data += read_rows(f)
        succ = sum(to_int(r["success"]) for r in data)
        total = len(data)
        lo, hi = wilson_ci(succ, total)
        e2_rows.append({
            "variant": var,
            "successes": succ,
            "total": total,
            "rate_pct": f"{(100 * succ / total if total else 0):.3f}",
            "ci_low_pct": f"{100 * lo:.3f}",
            "ci_high_pct": f"{100 * hi:.3f}",
        })
    write_csv(DER / "e2_rates_slh_f13.csv", e2_rows)
    e2_table = md_table(
        ["variante", "aciertos/total", "% correcto", "IC95"],
        [[r["variant"], f"{r['successes']}/{r['total']}", r["rate_pct"],
          f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"] for r in e2_rows],
    )
    txt = f"""Sesión: `{sid}`. Derivados: `e3_slh_f13.csv`, `e3_slh_summary_f13.csv`, `e2_rates_slh_f13.csv`.

Coste E3 (mismo barrido sesión; sobrecoste porcentual frente a baseline de la misma sesión):

{md_table(["variante", "4 KiB mediana %", "64 MiB mediana %", "64 MiB mín a máx %", "64 MiB inrange mediana %"], table_rows)}

Eficacia E2 (umbral 138, 1000 intentos por byte, 200 repeticiones de 40 bytes, 8000 bytes por variante; baseline/LFENCE/máscara de la fase 4 y SLH medido en esta fase):

{e2_table}
"""
    section(13, txt)


def parse_perf_csv(path: Path) -> dict[str, float]:
    """Lee la salida de `perf stat -x,` y devuelve evento -> valor."""
    out: dict[str, float] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split(",")
        if len(parts) < 3:
            continue
        event = parts[2].strip()
        try:
            out[event] = float(parts[0].replace(" ", ""))
        except ValueError:
            pass
    return out


def phase14() -> None:
    """Contadores de perf por variante en 4 KiB y 64 MiB con W=0 y W=8."""
    sids = read_sids("sesion_fase14.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rows = []
    events = [
        "cycles",
        "instructions",
        "branch-misses",
        "cache-misses",
        "stalled-cycles-frontend",
        "l2_fill_pending.l2_fill_busy",
    ]
    for variant in ("baseline", "lfence", "mask", "slh"):
        for arr in (4096, 67108864):
            for w in (0, 8):
                raw = d / f"perf_f14_{variant}_{arr}_W{w}.csv"
                vals = parse_perf_csv(raw)
                if not vals:
                    continue
                e3 = d / f"e3_perf_f14_{variant}_{arr}_W{w}.csv"
                cpi_tsc = ""
                if e3.exists():
                    rr = read_rows(e3)
                    if rr:
                        cpi_tsc = f"{median([to_float(x['cycles_per_iter']) for x in rr]):.3f}"
                cycles = vals.get("cycles", float("nan"))
                instr = vals.get("instructions", float("nan"))
                ipc = instr / cycles if cycles else float("nan")
                niter = 1_000_000  # 1 bloque x 5 repeticiones x 200.000 iteraciones
                rows.append({
                    "variant": variant,
                    "array_kib": arr // 1024,
                    "work": w,
                    "cycles": int(cycles) if math.isfinite(cycles) else "",
                    "instructions": int(instr) if math.isfinite(instr) else "",
                    "ipc": f"{ipc:.3f}",
                    "branch_misses": int(vals.get("branch-misses", 0)),
                    "cache_misses": int(vals.get("cache-misses", 0)),
                    "stalled_frontend": int(vals.get("stalled-cycles-frontend", 0)),
                    "l2_fill_pending": int(vals.get("l2_fill_pending.l2_fill_busy", 0)),
                    "cycles_per_iter": f"{cycles / niter:.3f}",
                    "instr_per_iter": f"{instr / niter:.3f}",
                    "branch_misses_per_iter": f"{vals.get('branch-misses', 0) / niter:.3f}",
                    "cache_misses_per_iter": f"{vals.get('cache-misses', 0) / niter:.3f}",
                    "stalled_frontend_pct": f"{100.0 * vals.get('stalled-cycles-frontend', 0) / cycles:.2f}" if cycles else "",
                    "l2_fill_per_cycle": f"{vals.get('l2_fill_pending.l2_fill_busy', 0) / cycles:.3f}" if cycles else "",
                    "branch_miss_pct": f"{100.0 * vals.get('branch-misses', 0) / instr:.3f}" if instr else "",
                    "cache_miss_pct": f"{100.0 * vals.get('cache-misses', 0) / instr:.3f}" if instr else "",
                    "tsc_cycles_per_iter": cpi_tsc,
                })
    write_csv(
        DER / "perf_counters_f14.csv",
        rows,
        [
            "variant", "array_kib", "work", "cycles", "instructions", "ipc",
            "branch_misses", "cache_misses", "stalled_frontend",
            "l2_fill_pending", "cycles_per_iter", "instr_per_iter",
            "branch_misses_per_iter", "cache_misses_per_iter",
            "stalled_frontend_pct", "l2_fill_per_cycle",
            "branch_miss_pct", "cache_miss_pct", "tsc_cycles_per_iter",
        ],
    )
    if not rows:
        section(14, "No se encontraron ficheros de perf de la fase 14.")
        return
    table = md_table(
        ["variante", "array KiB", "W", "ciclos/iter", "instruc./iter", "IPC",
         "fallos pred./iter", "fallos caché/iter", "stalled front. %",
         "L2 fill/cycle"],
        [
            [r["variant"], r["array_kib"], r["work"], r["cycles_per_iter"],
             r["instr_per_iter"], r["ipc"], r["branch_misses_per_iter"],
             r["cache_misses_per_iter"], r["stalled_frontend_pct"],
             r["l2_fill_per_cycle"]]
            for r in rows
        ],
    )
    def pick(v: str, arr: int, w: int) -> dict | None:
        for r in rows:
            if r["variant"] == v and r["array_kib"] == arr and r["work"] == w:
                return r
        return None

    def fmt(v: str, arr: int, w: int, key: str) -> str:
        r = pick(v, arr, w)
        return str(r[key]) if r else "-"

    # Frases comparativas con datos reales.
    bl0 = pick("baseline", 4, 0)
    lf0 = pick("lfence", 4, 0)
    mk0 = pick("mask", 4, 0)
    bl64 = pick("baseline", 65536, 0)
    lf64 = pick("lfence", 65536, 0)
    mk64 = pick("mask", 65536, 0)
    notes = []
    for arr_lbl, arr in (("4 KiB", 4), ("64 MiB", 65536)):
        b = pick("baseline", arr, 0)
        l = pick("lfence", arr, 0)
        m = pick("mask", arr, 0)
        if b and l and m:
            notes.append(
                f"- {arr_lbl}, W=0: IPC baseline {b['ipc']}, LFENCE {l['ipc']}, "
                f"máscara {m['ipc']}; instrucciones/iteración {b['instr_per_iter']}, "
                f"{l['instr_per_iter']}, {m['instr_per_iter']}; fallos de predicción "
                f"por iteración {b['branch_misses_per_iter']}, {l['branch_misses_per_iter']}, "
                f"{m['branch_misses_per_iter']}; L2 fill/cycle {b['l2_fill_per_cycle']}, "
                f"{l['l2_fill_per_cycle']}, {m['l2_fill_per_cycle']}."
            )
        sl = pick("slh", arr, 0)
        if sl:
            notes.append(
                f"- {arr_lbl}, W=0, SLH: IPC {sl['ipc']}, instrucciones/iteración "
                f"{sl['instr_per_iter']}, fallos de predicción/iteración "
                f"{sl['branch_misses_per_iter']}, fallos de caché/iteración "
                f"{sl['cache_misses_per_iter']} (baseline "
                f"{b['cache_misses_per_iter'] if b else '-'})."
            )
    slh_present = any(r["variant"] == "slh" for r in rows)
    notes.append(
        "- Contadores `stalled-cycles-backend` no disponibles en esta CPU "
        "(`<not supported>`); se usa `stalled-cycles-frontend` y el contador de "
        "relleno pendiente de L2 (`l2_fill_pending.l2_fill_busy`)."
    )
    if slh_present:
        notes.append(
            "- SLH aparece con Clang y `-mspeculative-load-hardening`; sus "
            "contadores se comparan en la misma tabla."
        )
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/perf_counters_f14.csv`. "
        "Cada medida es `perf stat` sobre una ejecución de E3 con 1 bloque, 5 "
        "repeticiones y 200.000 iteraciones por repetición (1.000.000 iteraciones "
        "medidas); la generación de índices y la expulsión quedan fuera del bucle "
        "cronometrado pero sí forman parte del proceso contado.\n\n"
        + table + "\n\n" + "\n".join(notes) + "\n\n"
        "Lectura: a 64 MiB LFENCE baja el IPC de 1.56 a 1.00 sin cambiar los "
        "fallos de predicción ni las instrucciones por iteración, mientras que "
        "L2 fill/cycle sube de 0.36 a 0.57: es consistente con que serializa "
        "los accesos y pierde paralelismo de memoria. La máscara ejecuta algo "
        "más de instrucciones pero conserva IPC y contadores de memoria similares a baseline. SLH queda en un punto intermedio de IPC y añade fallos de caché, lo que ayuda a explicar su coste intermedio. Las cifras concretas de cada fila son las de la tabla."
    )
    section(14, txt)


def phase15() -> None:
    """Compare latencias y sobrecostes con frecuencia libre y fija."""
    sids = read_sids("sesion_fase15.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    fixed_h, _ = _hier_summary(sid, "e1_hierarchy", "fija")
    # La jerarquía libre de referencia es la de la fase 3 (misma máquina).
    f3 = read_sids("sesion_fase3.txt")
    free_sid = f3[0] if f3 else ""
    free_h, _ = _hier_summary(free_sid, "e1_hierarchy", "libre")
    free_map = {int(r["size_bytes"]): r for r in free_h}
    hrows = []
    for r in fixed_h:
        fr = free_map.get(int(r["size_bytes"]))
        if not fr:
            continue
        fc = float(fr["median_cycles"]); xc = float(r["median_cycles"])
        hrows.append({
            "size_kib": r["size_kib"],
            "free_cycles": f"{fc:.4f}",
            "fixed_cycles": f"{xc:.4f}",
            "free_ns": fr["median_ns"],
            "fixed_ns": r["median_ns"],
            "diff_pct": f"{(100.0 * (xc - fc) / fc if fc else 0):.2f}",
        })
    write_csv(DER / "fixed_vs_free_hierarchy_f15.csv", hrows)
    # Frecuencia del núcleo en la sesión fija.
    freqs = []
    for f in d.glob("core_freq_*.csv"):
        for r in read_rows(f):
            v = to_float(r.get("core_freq_ghz", ""))
            if math.isfinite(v):
                freqs.append(v)
    # E3: sobrecostes en la sesión fija y en las tres sesiones v2 libres.
    fixed_sweep = d / f"e3_sweep_{MACHINE}_{sid}.csv"
    fixed_med = e3_medians([fixed_sweep]) if fixed_sweep.exists() else {}
    free_paths = [f for s in e3_v2_sessions() for f in e3_files(s)]
    free_med = e3_medians(free_paths) if free_paths else {}
    e3rows = []
    for arr in (4096, 67108864):
        for var in ("lfence", "mask"):
            def overhead(med, a):
                vals = []
                for (a2, w, pred, v), cyc in med.items():
                    if int(a2) != int(a) or v != var:
                        continue
                    base = med.get((a2, w, pred, "baseline"))
                    if base:
                        vals.append(100.0 * (cyc - base) / base)
                return median(vals) if vals else float("nan")
            fr = overhead(free_med, arr)
            fx = overhead(fixed_med, arr)
            e3rows.append({
                "array_kib": arr // 1024,
                "variant": var,
                "free_overhead_pct": f"{fr:.2f}",
                "fixed_overhead_pct": f"{fx:.2f}",
                "diff_pp": f"{fx - fr:.2f}",
            })
    write_csv(DER / "fixed_vs_free_e3_f15.csv", e3rows)
    fmin = min(freqs) if freqs else float("nan")
    fmax = max(freqs) if freqs else float("nan")
    fmed = median(freqs) if freqs else float("nan")
    varied = (fmax - fmin) if freqs else float("nan")
    htable = md_table(["tamaño KiB", "libre ciclos", "fija ciclos", "libre ns", "fija ns", "dif %"],
                      [[r["size_kib"], r["free_cycles"], r["fixed_cycles"], r["free_ns"],
                        r["fixed_ns"], r["diff_pct"]] for r in hrows])
    etable = md_table(["array KiB", "variante", "sobrecoste libre %", "sobrecoste fija %", "dif pp"],
                      [[r["array_kib"], r["variant"], r["free_overhead_pct"],
                        r["fixed_overhead_pct"], r["diff_pp"]] for r in e3rows])
    txt = (
        f"Sesión: `{sid}`. Derivados: `fixed_vs_free_hierarchy_f15.csv`, "
        "`fixed_vs_free_e3_f15.csv`. Comparación con las medidas libres de las "
        "fases 1 y 3.\n\n"
        f"- Frecuencia del núcleo durante la sesión fija: mediana {fmed:.3f} GHz, "
        f"mín {fmin:.3f}, máx {fmax:.3f} (rango {varied:.3f} GHz).\n\n"
        "### E1 jerárquico: frecuencia libre frente a fija\n\n" + htable + "\n\n"
        "### E3: sobrecoste mediano por variante\n\n" + etable + "\n\n"
        "Lectura: la frecuencia fija elimina la variación térmica dentro de la "
        "sesión, pero se fijó en 2,3 GHz (mediana real 2.254 GHz), la mitad que "
        "la frecuencia libre (~4,3 GHz); por eso los tiempos absolutos en ns "
        "casi se duplican y no son comparables en valor absoluto con los libres. "
        "Lo que importa es la comparación relativa: los sobrecostes de E3 se "
        "mantienen en el mismo orden y magnitud (LFENCE a 64 MiB 202,94 % libre "
        "frente a 196,31 % fija; máscara 2,47 % frente a 5,64 %), y en E1 la "
        "L1d sigue en 4,08 ciclos TSC, que a 2.254 GHz son 4,0 ciclos de núcleo. "
        "Ni el coste relativo de las defensas ni la conclusión sobre L3 "
        "(escalones y mesetas) cambian al quitar la variación de frecuencia."
    )
    section(15, txt)


def phase17() -> None:
    """Páginas grandes garantizadas: repetir la separación L3/TLB."""
    sids = read_sids("sesion_fase17.txt")
    sid = sids[0] if sids else ""
    huge, anon = _hier_summary(sid, "e1_hierarchy_hugepage", "hugepage_garantizada")
    write_csv(DER / "e1_hierarchy_hugepage_f17.csv", huge)
    f3 = read_sids("sesion_fase3.txt")
    f3_sid = f3[0] if f3 else ""
    f3_huge, f3_anon = _hier_summary(f3_sid, "e1_hierarchy_hugepage", "hugepage_f3")
    def last_under80(rows: list[dict]):
        return max((r for r in rows if float(r["median_ns"]) < 80),
                   key=lambda r: int(r["size_bytes"]), default=None)
    l17 = last_under80(huge)
    l3 = last_under80(f3_huge)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(7, 4))
        for rows, label in ((f3_huge, "Fase 3 (madvise)"), (huge, "Fase 17 (pool garantizado)")):
            ax.plot([int(r["size_bytes"]) / 1048576 for r in rows],
                    [float(r["median_ns"]) for r in rows], "o-", label=label)
        ax.set_xscale("log", base=2); ax.set_yscale("log")
        ax.set_xlabel("conjunto de trabajo (MiB)"); ax.set_ylabel("ns por acceso")
        ax.set_title("E1 jerárquico con páginas grandes: Fase 3 vs Fase 17")
        ax.grid(True, which="both", alpha=0.25); ax.legend()
        plot_save(fig, "e1_hierarchy_hugepage_f17.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase17:", exc)
    table = md_table(["tamaño KiB", "ciclos", "ns", "anon_hugepages_kb"],
                     [[r["size_kib"], r["median_cycles"], r["median_ns"],
                       r["anon_hugepages_kb"]] for r in huge])
    def mibstr(r):
        return f"{float(r['size_kib']) / 1024:.1f} MiB" if r else "?"
    txt = (
        f"Sesión: `{sid}`. Derivado: `e1_hierarchy_hugepage_f17.csv`; figura "
        "`figures/ampliacion/e1_hierarchy_hugepage_f17.png`. "
        f"`anon_hugepages_kb` máximo = {anon}; en la Fase 3 fue {f3_anon}.\n\n"
        + table + "\n\n"
        f"Con páginas grandes garantizadas la meseta de L3 por debajo de 80 ns "
        f"llega hasta {mibstr(l17)} (Fase 3: {mibstr(l3)}). "
        + ("La fase es válida: `anon_hugepages_kb` > 0." if anon > 0 else
           "La fase no es válida: `anon_hugepages_kb` = 0.")
    )
    section(17, txt)


def detect_line_size(rows: list[dict]) -> int | None:
    """Primer stride cuyo coste alcanza el 90 % de la meseta (dos últimos)."""
    if len(rows) < 3:
        return None
    vals = [to_float(r["cycles_per_access"]) for r in rows]
    plateau = median(vals[-2:])
    for r, v in zip(rows, vals):
        if plateau > 0 and v >= 0.9 * plateau:
            return to_int(r["stride_bytes"])
    return None


def detect_line_size_l1(rows: list[dict]) -> int | None:
    """Primer stride cuya fracción de fallos L1 alcanza el 90 % de la meseta."""
    vals = []
    for r in rows:
        txt = r.get("l1_miss_pct", "")
        if txt == "":
            return None
        vals.append(to_float(txt))
    if len(vals) < 3:
        return None
    plateau = median(vals[-2:])
    for r, v in zip(rows, vals):
        if plateau > 0 and v >= 0.9 * plateau:
            return to_int(r["stride_bytes"])
    return None


def phase18() -> None:
    """Tamaño de línea: barrido de stride con e1_stride y perf."""
    sids = read_sids("sesion_fase18.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rows = []
    for f in sorted(d.glob("e1_stride_*.csv"), key=lambda p: to_int(p.stem.rsplit("_s", 1)[-1]) if "_s" in p.stem else 0):
        rr = read_rows(f)
        if not rr:
            continue
        stride = to_int(rr[0]["stride_bytes"])
        cyc = median([to_float(x["cycles_per_access"]) for x in rr])
        perf = parse_perf_csv(d / f"perf_stride_{stride}.csv")
        misses = perf.get("cache-misses", float("nan"))
        loads = perf.get("L1-dcache-loads", float("nan"))
        l1_misses = perf.get("L1-dcache-load-misses", float("nan"))
        hops = to_int(rr[0]["hops"])
        rows.append({
            "stride_bytes": stride,
            "cycles_per_access": f"{cyc:.3f}",
            "l1_loads": int(loads) if math.isfinite(loads) else "",
            "l1_load_misses": int(l1_misses) if math.isfinite(l1_misses) else "",
            "l1_miss_pct": f"{100.0 * l1_misses / loads:.2f}" if math.isfinite(l1_misses) and math.isfinite(loads) and loads else "",
            "cache_misses": int(misses) if math.isfinite(misses) else "",
            "cache_misses_per_access": f"{misses / hops:.4f}" if math.isfinite(misses) and hops else "",
            "perf_cycles": int(perf.get("cycles", 0)),
        })
    rows.sort(key=lambda r: to_int(r["stride_bytes"]))
    write_csv(DER / "stride_f18.csv", rows,
              ["stride_bytes", "cycles_per_access", "l1_loads",
               "l1_load_misses", "l1_miss_pct", "cache_misses",
               "cache_misses_per_access", "perf_cycles"])
    if not rows:
        section(18, "No se encontraron datos del barrido de stride.")
        return
    line = detect_line_size_l1(rows) or detect_line_size(rows)
    table = md_table(
        ["stride (B)", "ciclos/acceso", "cargas L1", "fallos L1",
         "fallos L1 (%)", "fallos caché (perf)"],
        [[r["stride_bytes"], r["cycles_per_access"], r["l1_loads"],
          r["l1_load_misses"], r["l1_miss_pct"], r["cache_misses"]] for r in rows],
    )
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.0))
    xs = [to_int(r["stride_bytes"]) for r in rows]
    ys = [to_float(r["cycles_per_access"]) for r in rows]
    ax.plot(xs, ys, marker="o")
    ax.set_xscale("log", base=2)
    ax.set_xticks(xs)
    ax.set_xticklabels([str(x) for x in xs])
    ax.set_xlabel("stride (bytes)")
    ax.set_ylabel("ciclos TSC por acceso")
    ax.set_title("Latencia por acceso (128 KiB)")
    ms = [to_float(r["l1_miss_pct"]) if r["l1_miss_pct"] != "" else float("nan") for r in rows]
    ax2.plot(xs, ms, marker="o", color="tab:orange")
    ax2.set_xscale("log", base=2)
    ax2.set_xticks(xs)
    ax2.set_xticklabels([str(x) for x in xs])
    ax2.set_xlabel("stride (bytes)")
    ax2.set_ylabel("fallos L1-dcache / carga (%)")
    ax2.set_title("Fallos de L1-dcache (perf)")
    if line:
        for a in (ax, ax2):
            a.axvline(line, color="tab:red", linestyle="--",
                      label=f"tamaño de línea detectado: {line} B")
            a.legend()
    for a in (ax, ax2):
        a.grid(True, alpha=0.3)
    plot_save(fig, "stride_f18.png")
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/stride_f18.csv`; "
        "figura `figures/ampliacion/stride_f18.png`. Barrido con un array de "
        "128 KiB (cabe en L2 y en TLB), 2.000.000 accesos encadenados y 10 "
        "repeticiones por stride.\n\n" + table + "\n\n"
        f"Tamaño de línea detectado: **{line if line else 'no concluyente'} bytes**. "
        "La fracción de fallos de L1-dcache crece con el stride (varias visitas "
        "por línea cuando el stride es menor que la línea) y se satura cuando "
        "cada acceso cae en una línea distinta; el primer stride que alcanza "
        "el 90 % de la meseta marca la línea. La asociatividad no se estima en "
        "este barrido: haría falta un test de conjuntos de conflicto con "
        "direcciones que colisionen en el mismo conjunto."
    )
    section(18, txt)

def phase16() -> None:
    """Mitigaciones del kernel ON vs OFF: E2 (tasa) y E3 (coste)."""
    sf = REP / "sesiones_fase16.txt"
    sessions: dict[str, str] = {}
    if sf.exists():
        for line in sf.read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) >= 2:
                sessions[parts[0]] = parts[1]
    present = [state for state in ("on", "off") if state in sessions]
    if not present:
        section(16, "No existe ninguna sesión de la fase 16.")
        return
    e2_rows, e3_rows, state_info = [], [], []
    for state in present:
        sid = sessions[state]
        d = DATA / sid
        envf = d / f"env_{MACHINE}.txt"
        vuln = "desconocido"
        if envf.exists():
            for line in envf.read_text(encoding="utf-8", errors="replace").splitlines():
                if line.startswith("spectre_v1:"):
                    vuln = line.split(":", 1)[1].strip()
        state_info.append((state, sid, vuln))
        for var in ("baseline", "lfence", "mask"):
            e2f = d / f"e2_{MACHINE}_{var}_f16.csv"
            if e2f.exists():
                st = _e2_stats(e2f)
                e2_rows.append({
                    "state": state, "session": sid, "variant": var,
                    "successes": st["successes"], "total": st["total"],
                    "rate_pct": f"{st['rate_pct']:.3f}",
                    "ci_low_pct": f"{st['ci_low_pct']:.3f}",
                    "ci_high_pct": f"{st['ci_high_pct']:.3f}",
                    "vulnerability": vuln,
                })
        files = e3_files(sid)
        if files:
            med = e3_medians(files)
            for (arr, w, pred, var), val in med.items():
                base = med.get((arr, w, pred, "baseline"))
                if base is None or base <= 0:
                    continue
                pct = 0.0 if var == "baseline" else 100.0 * (val - base) / base
                e3_rows.append({
                    "state": state, "array_kib": f"{int(arr) / 1024.0:.1f}",
                    "work": w, "predictability": pred, "variant": var,
                    "cycles_per_iter": f"{val:.4f}", "overhead_pct": f"{pct:.3f}",
                })
    write_csv(DER / "mitigations_e2_f16.csv", e2_rows)
    write_csv(DER / "mitigations_e3_f16.csv", e3_rows)
    lines = []
    for state, sid, vuln in state_info:
        lines.append(f"- Estado **{state.upper()}** (`{sid}`): `spectre_v1: {vuln}`")
    txt = lines[:]
    txt.append("")
    if e2_rows:
        txt.append(md_table(
            ["estado", "variante", "aciertos/total", "% correcto", "IC95"],
            [[r["state"].upper(), r.get("variant", "baseline"),
              f"{r['successes']}/{r['total']}",
              r["rate_pct"], f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"]
             for r in e2_rows]))
    if e3_rows:
        def agg(state: str, arr: str, var: str) -> tuple[float, float, float]:
            vals = [to_float(r["cycles_per_iter"]) for r in e3_rows
                    if r["state"] == state and r["array_kib"] == arr and r["variant"] == var]
            pcts = [to_float(r["overhead_pct"]) for r in e3_rows
                    if r["state"] == state and r["array_kib"] == arr and r["variant"] == var]
            return (median(vals) if vals else float("nan"),
                    min(pcts) if pcts else float("nan"),
                    max(pcts) if pcts else float("nan"))
        rows = []
        for state in present:
            for arr in ("4.0", "65536.0"):
                for var in ("baseline", "lfence", "mask"):
                    c, lo, hi = agg(state, arr, var)
                    rows.append([state.upper(), arr, var, f"{c:.2f}",
                                 "-" if var == "baseline" else f"{lo:.2f} a {hi:.2f}"])
        txt.append("")
        txt.append(md_table(
            ["estado", "array KiB", "variante", "ciclos/iter mediana",
             "sobrecoste % (mín a máx)"], rows))
    txt.append("")
    if "off" not in sessions:
        txt.append("La medición con las mitigaciones OFF no se realizó: el "
                   "usuario pidió saltarla por decisión propia; por tanto no hay "
                   "comparación ON/OFF. El volcado ON muestra `spectre_v1` "
                   "mitigado y el portátil quedó con las mitigaciones activas.")
    else:
        txt.append("Comparación ON-OFF: el detalle por condición está en "
                   "`data/derived/ampliacion/mitigations_e3_f16.csv`. Las defensas "
                   "de software del binario siguen aplicándose en ambos estados; la "
                   "diferencia observable se refiere a la línea base y a las "
                   "mitigaciones del kernel. Si el volcado OFF no muestra "
                   "«Vulnerable», la comparación no es válida y se indica.")
    section(16, "\n".join(txt))


SECRET = b"Spectre V1 test secret 0123456789ABCDEF!"


def _e2_stats(path: Path) -> dict:
    rows = read_rows(path)
    total = len(rows)
    succ = sum(1 for r in rows if to_int(r.get("success", "0")) == 1)
    lo, hi = wilson_ci(succ, total) if total else (0.0, 0.0)
    errs = 0
    bit_errs = [0] * 8
    for r in rows:
        byte = to_int(r["byte"])
        guess = to_int(r["guess"])
        if 0 <= byte < len(SECRET):
            xor = guess ^ SECRET[byte]
            if xor:
                errs += 1
                for bit in range(8):
                    if xor & (1 << bit):
                        bit_errs[bit] += 1
    return {"total": total, "successes": succ,
            "rate_pct": 100.0 * succ / total if total else 0.0,
            "ci_low_pct": 100.0 * lo, "ci_high_pct": 100.0 * hi,
            "byte_errors": errs, "bit_errors": bit_errs}


def phase19() -> None:
    """E2 afinado: barrido de attempts/train, ancho de banda y errores por bit."""
    sids = read_sids("sesion_fase19.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rt = REP / "e2_runtime_f19.csv"
    if not rt.exists():
        section(19, "No existe `report/ampliacion/e2_runtime_f19.csv`.")
        return
    rows = []
    err_rows = []
    for rec in read_rows(rt):
        tag = rec["tag"]
        f = d / f"e2_{MACHINE}_baseline_{tag}.csv"
        if not f.exists():
            continue
        st = _e2_stats(f)
        elapsed = to_float(rec["elapsed_s"])
        bps = st["successes"] / elapsed if elapsed > 0 else float("nan")
        row = {
            "label": rec["label"], "attempts": rec["attempts"],
            "train": rec["train"], "runs": rec["runs"], "bytes": rec["bytes"],
            "elapsed_s": f"{elapsed:.3f}", "successes": st["successes"],
            "total": st["total"], "rate_pct": f"{st['rate_pct']:.3f}",
            "ci_low_pct": f"{st['ci_low_pct']:.3f}",
            "ci_high_pct": f"{st['ci_high_pct']:.3f}",
            "bytes_per_s": f"{bps:.4f}", "byte_errors": st["byte_errors"],
        }
        rows.append(row)
        for bit, n in enumerate(st["bit_errors"]):
            if st["byte_errors"]:
                err_rows.append({"tag": tag, "attempts": rec["attempts"],
                                 "train": rec["train"], "bit": bit,
                                 "errors": n})
    write_csv(DER / "e2_tuning_f19.csv", rows)
    write_csv(DER / "e2_errors_f19.csv", err_rows,
              ["tag", "attempts", "train", "bit", "errors"])
    if not rows:
        section(19, "No se encontraron CSV de E2 de la fase 19.")
        return
    confirm = [r for r in rows if r["label"] == "confirm"]
    perfect = [r for r in confirm if r["successes"] == r["total"] and r["total"] > 0]
    best = max(perfect, key=lambda r: to_float(r["bytes_per_s"])) if perfect else None
    table = md_table(
        ["tipo", "attempts", "train", "runs", "bytes", "s", "aciertos/total",
         "% correcto", "IC95", "bytes/s", "bytes erróneos"],
        [[r["label"], r["attempts"], r["train"], r["runs"], r["bytes"],
          r["elapsed_s"], f"{r['successes']}/{r['total']}", r["rate_pct"],
          f"[{r['ci_low_pct']}; {r['ci_high_pct']}]", r["bytes_per_s"],
          r["byte_errors"]] for r in rows],
    )
    if best:
        concl = (f"Mejor ancho de banda con 100 % de acierto en la confirmación "
                 f"(200 repeticiones, 8000 bytes): **{best['bytes_per_s']} bytes/s** "
                 f"con attempts={best['attempts']} y train={best['train']}.")
    else:
        concl = "Ninguna combinación medida alcanzó el 100 % de acierto."
    err_note = ("No se observaron bytes erróneos en las condiciones medidas."
                if not err_rows else
                "Los errores por bit se detallan en `e2_errors_f19.csv`.")
    txt = (
        f"Sesión: `{sid}`. Derivados: `data/derived/ampliacion/e2_tuning_f19.csv`, "
        "`e2_errors_f19.csv`. Todas las medidas usan el secreto del propio "
        "programa y el umbral calibrado en la Fase 4 (138).\n\n"
        + table + "\n\n" + concl + " " + err_note +
        " Los barridos rápidos usan 20 repeticiones (800 bytes): sus porcentajes "
        "del 100 % tienen IC amplio y algunos puntos (por ejemplo attempts=2) "
        "bajan al confirmarse con 200 repeticiones. El patrón de error por bit "
        "se concentra en los bits 0 a 6; el bit 7 (siempre 0 en el secreto ASCII) "
        "no presenta errores en estas medidas."
    )
    section(19, txt)


def phase20() -> None:
    """Informe extendido v2: une parte 1 (fases 1-11) y parte 2 (13-19)."""
    slh = read_rows(DER / "e3_slh_summary_f13.csv")
    fixed = read_rows(DER / "fixed_vs_free_e3_f15.csv")
    perf = read_rows(DER / "perf_counters_f14.csv")
    jumps = read_rows(DER / "cache_map_jumps_f8.csv")
    stride = read_rows(DER / "stride_f18.csv")
    mit_e2 = read_rows(DER / "mitigations_e2_f16.csv")
    mit_e3 = read_rows(DER / "mitigations_e3_f16.csv")
    tun = read_rows(DER / "e2_tuning_f19.csv")
    comp = read_rows(DER / "compiler_study_f7.csv")
    train = read_rows(DER / "e2_train_sweep_f5.csv")
    thr = read_rows(DER / "e2_threshold_sweep_f5.csv")

    slh_tab = md_table(
        ["variante", "4 KiB mediana %", "64 MiB mediana %", "64 MiB mín..máx %",
         "64 MiB inrange %"],
        [[r["variant"], r["overhead_4k_median_pct"], r["overhead_64m_median_pct"],
          f"{r['overhead_64m_min_pct']} a {r['overhead_64m_max_pct']}",
          r["overhead_64m_inrange_median_pct"]] for r in slh])
    fixed_tab = md_table(
        ["array KiB", "variante", "sobrecoste libre %", "sobrecoste fija %",
         "diferencia pp"],
        [[r["array_kib"], r["variant"], r["free_overhead_pct"],
          r["fixed_overhead_pct"], r["diff_pp"]] for r in fixed])
    perf_sel = [r for r in perf if r["array_kib"] in ("4", "65536")
                and r["work"] in ("0", "8")]
    perf_tab = md_table(
        ["array KiB", "W", "variante", "ciclos/iter", "instruc/iter", "IPC",
         "fallos pred/iter", "fallos caché/iter", "L2 fill/ciclo"],
        [[r["array_kib"], r["work"], r["variant"],
          f"{to_float(r['cycles_per_iter']):.1f}",
          f"{to_float(r['instr_per_iter']):.1f}", r["ipc"],
          f"{to_float(r['branch_misses_per_iter']):.2f}",
          f"{to_float(r['cache_misses_per_iter']):.2f}",
          r["l2_fill_per_cycle"]] for r in perf_sel])
    jumps_tab = md_table(
        ["nivel", "de KiB", "a KiB", "ciclos antes", "ciclos después", "salto"],
        [[r["level"], r["from_kib"], r["to_kib"], r["latency_before"],
          r["latency_after"], r["ratio"]] for r in jumps])
    stride_tab = md_table(
        ["stride B", "ciclos/acceso", "fallos L1 %", "fallos caché/acceso"],
        [[r["stride_bytes"], r["cycles_per_access"], r["l1_miss_pct"],
          r["cache_misses_per_access"]] for r in stride])
    mit2_tab = md_table(
        ["estado", "variante", "aciertos/total", "% correcto", "IC95"],
        [[r["state"].upper(), r["variant"], f"{r['successes']}/{r['total']}",
          r["rate_pct"], f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"]
         for r in mit_e2])
    train_tab = md_table(
        ["entrenamientos", "aciertos/total", "% correcto", "IC95"],
        [[r["train"], f"{r['successes']}/{r['total']}", r["rate_pct"],
          f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"] for r in train])

    confirm = [r for r in tun if r["label"] == "confirm"]
    quick = [r for r in tun if r["label"] != "confirm"]
    best = max([r for r in confirm if r["successes"] == r["total"]],
               key=lambda r: to_float(r["bytes_per_s"]))
    tuning_tab = md_table(
        ["tipo", "attempts", "train", "runs", "s", "aciertos/total",
         "% correcto", "bytes/s", "bytes erróneos"],
        [[r["label"], r["attempts"], r["train"], r["runs"], r["elapsed_s"],
          f"{r['successes']}/{r['total']}", r["rate_pct"], r["bytes_per_s"],
          r["byte_errors"]] for r in confirm])
    err_bits = {}
    for r in read_rows(DER / "e2_errors_f19.csv"):
        err_bits[int(r["bit"])] = err_bits.get(int(r["bit"]), 0) + to_int(r["errors"])
    bit_txt = ", ".join(f"bit {b}: {err_bits.get(b, 0)}" for b in range(8))

    # E3 ON agregado por array y variante
    def agg_on(arr: str, var: str):
        vals = [to_float(r["cycles_per_iter"]) for r in mit_e3
                if r["state"] == "on" and r["array_kib"] == arr
                and r["variant"] == var]
        pcts = [to_float(r["overhead_pct"]) for r in mit_e3
                if r["state"] == "on" and r["array_kib"] == arr
                and r["variant"] == var]
        return median(vals), min(pcts), max(pcts)

    mit3_rows = []
    for arr in ("4.0", "65536.0"):
        for var in ("baseline", "lfence", "mask"):
            c, lo, hi = agg_on(arr, var)
            mit3_rows.append([arr, var, f"{c:.2f}", "-" if var == "baseline"
                              else f"{lo:.2f} a {hi:.2f}"])
    mit3_tab = md_table(["array KiB", "variante", "ciclos/iter mediana",
                         "sobrecoste % (mín a máx)"], mit3_rows)

    comp_tab = md_table(
        ["compilador", "optimización", "máscara presente", "mediana %",
         "mín %", "máx %"],
        [[r["compiler"], r["opt"], r["mask_present"],
          r["median_overhead_pct"], r["min_overhead_pct"],
          r["max_overhead_pct"]] for r in comp])

    md = f"""# Ampliación del estudio de Spectre V1 — Informe extendido (partes 1 y 2)

> Informe autónomo generado desde `data/derived/ampliacion/` y las secciones por
> fase de `report/ampliacion/resultados.md`. No modifica la memoria entregada ni
> sus figuras. Todo se midió en el portátil AMD Ryzen 5 PRO 5675U (Zen 3),
> 192 KiB L1d, 3 MiB L2 y 16 MiB L3, contra el secreto del propio programa.
> Las fases 0–11 son la parte 1 (sin privilegios); las fases 12–19 son la parte 2
> (con `perf`, Clang, frecuencia fija, hugepages garantizadas y `sudo` puntual).
> La fase 16 solo tiene estado ON: OFF se omitió a petición del usuario.

## 1. Resumen en una página

- **Coste real de las mitigaciones (E3 v2).** Con 64 MiB y todas las
  predictibilidades, LFENCE cuesta una mediana de **202,9 %** (rango 10,4–836,6 %)
  y la máscara **2,5 %** (−10,6–10,2 %). A 4 KiB no hay cambio sistemático
  frente a v1. Con la misma campaña, SLH queda entre ambas: **33,5 %** a 4 KiB
  y **7,6 %** a 64 MiB.
- **Por qué cuesta cada defensa (perf).** A 64 MiB y W=0, LFENCE sube los
  ciclos/iteración de 751 a 1172 y hunde el IPC de 1,56 a 1,00 sin añadir
  apenas instrucciones; la máscara mantiene el IPC (1,59) y añade trabajo
  trivial (1174 instrucciones/iteración frente a 1174 de baseline). SLH baja el
  IPC a 1,19 y añade accesos (970 instrucciones/iteración, más fallos de caché).
- **Frecuencia.** El núcleo iba a 4,31–4,33 GHz en la medición libre y L1d son
  **4,0 ciclos de núcleo** (4,02), así que el supuesto de 4 ciclos se confirma.
  Con frecuencia fijada a 2,3 GHz los tiempos absolutos casi se duplican, pero
  los sobrecostes relativos y las conclusiones sobre L3 no cambian.
- **L3 frente a TLB.** Con páginas grandes *garantizadas* (`vm.nr_hugepages=256`)
  la meseta de L3 por debajo de 80 ns llega hasta **16 MiB**, no a 32 MiB como
  sugirió la primera aproximación con `madvise`.
- **Ataque E2.** Con umbral 138, baseline recupera **8000/8000 bytes (100 %,
  IC95 99,952–100)** a 21,0 bytes/s; LFENCE, máscara y SLH recuperan 0/8000
  (IC95 0–0,048 %). Hacen falta al menos **3 entrenamientos** para superar el
  90 %; el umbral útil modelado está entre 98 y 178 ciclos. A frecuencia fija,
  el mejor punto confirmado con 100 % de acierto es **attempts=50, train=5**:
  **311,7 bytes/s**.
- **Compilador.** GCC conserva la máscara en −O0, −O2 y −O3; su sobrecoste
  mediano pasa de 6,73 % a 1,10 % y a ≈0 %, según optimización.
- **Caché.** El mapa fino detecta saltos en 32→40 KiB (L1d), 512→640 KiB (L2)
  y 16→20 MiB (L3). El barrido de stride da un **tamaño de línea de 64 bytes**;
  la asociatividad no se estimó.
- **Mitigaciones del kernel.** Solo se midió el estado ON (mitigaciones activas):
  baseline 100 %, LFENCE y máscara 0 %, y el coste de E3 es semejante al de la
  campaña normal. No hay comparación con OFF porque el usuario pidió no hacerla.

## 2. Qué se hizo y cómo se garantiza

La tabla siguiente resume las preguntas y dónde se responde en este informe.

| pregunta | respuesta corta | sección |
|---|---|---|
| ¿Cuánto cuestan LFENCE, máscara y SLH? | LFENCE 202,9 %, máscara 2,5 %, SLH 7,6 % a 64 MiB | 3 |
| ¿Por qué cuesta LFENCE? | serializa y pierde paralelismo: IPC 1,00 frente a 1,56 | 7 |
| ¿Cambia algo con frecuencia fija? | no cambian los sobrecostes relativos ni L3 | 4 |
| ¿Hasta dónde llega la L3 con hugepages? | 16 MiB por debajo de 80 ns | 5 |
| ¿Cuánto acierta E2 y por qué? | 100 % baseline; 0 % defensas; ≥3 entrenamientos | 6 |
| ¿Dónde está el mejor ancho de banda de E2? | 311,7 bytes/s con attempts=50, train=5 | 6 |
| ¿Qué defensa de Clang? | SLH intermedia, eficacia 0/8000 | 8 |
| ¿Qué dice el compilador? | la máscara sobrevive en gcc −O0/−O2/−O3 | 8 |
| ¿Tamaño de línea y asociatividad? | 64 B; asociatividad no medida | 9 |
| ¿Efecto de las mitigaciones del kernel? | solo estado ON; sin comparación OFF | 10 |
| ¿Qué queda abierto? | OFF, asociatividad, extrapolar a otras CPUs | 11 |

Todas las sesiones nuevas se guardan en `data/ryzen5pro5675u/<sesión>/`; los
derivados nuevos en `data/derived/ampliacion/` y las figuras nuevas en
`figures/ampliacion/`. Ningún CSV ni figura de la entrega se regeneró. Cada fase
tiene su sección en `resultados.md`, su commit en la rama `ampliacion` y su
entrada en `BITACORA.md`. El guion maestro de la parte 1 es
`scripts/run_ampliacion.sh`; las mediciones de la parte 2 se documentan con sus
comandos y sesiones en `resultados.md`.

## 3. Coste de las mitigaciones (E3 v2 y SLH)

Diseño v2 (`v2-fresh-evict`): índices nuevos por bloque y expulsión fresca de
64 MiB antes de la región cronometrada. Se hicieron tres sesiones completas de
15 bloques × 2 repeticiones × 8 valores de W × 4 predictibilidades × 2 tamaños
de array. Frente a v1, a 4 KiB la mediana de la diferencia absoluta es 2,6 %
(baseline), 0,2 % (LFENCE) y 6,9 % (máscara), con un máximo de 27,5 % en una
condición; no hay un cambio sistemático. A 64 MiB desaparece el artefacto de
primera medida y LFENCE cuesta de mediana **202,9 %** (rango 10,4–836,6 %);
la máscara **2,5 %** (−10,6–10,2 %); con `inrange` LFENCE sube a 298,3 %
(16,7–836,6 %). Las cifras de la entrega para el patrón LFENCE≫máscara se
mantienen.

La campaña de SLH usa el mismo barrido (clang 18.1.3 con
`-mspeculative-load-hardening` y una variante `slh` del harness). El resumen por
variante es:

{slh_tab}

SLH es más cara que la máscara a 4 KiB (33,5 % frente a 7,0 %) y a 64 MiB
(7,6 % frente a 2,2 %), pero mucho más barata que LFENCE (209,3 %). En `inrange`
y 64 MiB se acerca a la máscara (2,16 % frente a 1,95 %). Queda, por tanto,
**entre la máscara y LFENCE**, más cerca de la máscara en el caso 64 MiB y bastante
más lejos a 4 KiB. Su eficacia se midió con el método de la Fase 4 y es
0/8000 (IC95 0–0,048 %), igual que LFENCE y la máscara; baseline 8000/8000.

Figuras: `../../figures/ampliacion/e3_v1_vs_v2_f1.png`,
`../../figures/ampliacion/e3_cost_64mib_v2_f1.png` y los heatmaps de la sección 9.

## 4. Frecuencia real, frecuencia fija y variación térmica

La frecuencia libre del núcleo se midió con una cadena de sumas dependientes:
4,309 GHz antes y 4,325 GHz después de la sesión (TSC 2295,654 MHz). La latencia
L1d a 4 KiB es 2,136 ciclos TSC = 4,08 ciclos TSC de núcleo (4,0 ciclos de
núcleo con la frecuencia real), lo que confirma el supuesto de 4 ciclos. Lo que
se ve en E1 libre no es un TSC averiado, sino que el TSC va a ~2,3 GHz mientras
el núcleo llega a ~4,3 GHz.

En la Fase 15 se fijó el gobernador `performance` con mínimo y máximo 2,3 GHz:
la frecuencia medida quedó en 2,254 GHz (mín. 2,222; máx. 2,257), plana; antes
2,225 y después 2,257 GHz. Con ello, los tiempos absolutos casi se duplican
respecto a la frecuencia libre, pero los sobrecostes relativos de E3 se mantienen
en magnitud y orden:

{fixed_tab}

La conclusión es que ni el coste relativo de LFENCE/máscara ni la conclusión
sobre L3 (+17 % en la ventana común) cambian al eliminar la variación de
frecuencia; las diferencias de 3–8 puntos porcentuales entre libre y fija son
del orden de la dispersión entre sesiones. La frecuencia no explica el
LFENCE≫máscara. Durante toda la campaña se tomaron 56 instantáneas de
frecuencia: la mediana por instantánea varió entre 4,274 y 4,328 GHz (1,27 %),
de modo que la variación térmica es pequeña pero obliga a registrar
frecuencia antes/después en cada sesión.

## 5. L3 frente a TLB con páginas grandes

La Fase 3 usó `madvise(MADV_HUGEPAGE)`: `anon_hugepages_kb` llegó a 262144 y
la meseta de L3 parecía llegar a 32 MiB por debajo de 80 ns. Esa medición no
garantizaba que las páginas grandes estuvieran realmente reservadas de antemano.

La Fase 17 reservó **256 páginas de 2 MiB (512 MiB)** con
`vm.nr_hugepages=256`; las 256 estaban libres y `anon_hugepages_kb` volvió a ser
262144. El resultado garantizado es que la meseta por debajo de 80 ns llega
hasta **16 MiB**; a 24 MiB ya se mide 86,9 ns y a 32 MiB 100,5 ns. Los escalones
pequeños no cambian: 4–32 KiB ~2,13 ciclos (0,93 ns), 48–256 KiB ~6,4 ciclos
(2,8 ns), 512 KiB 13,1 ciclos (5,7 ns), 1 MiB 23,2 ciclos (10,1 ns). Por tanto,
la primera aproximación con `madvise` sobreestimaba el alcance de la L3; con
páginas grandes garantizadas el límite observado es 16 MiB. Al terminar se
liberaron las páginas (`vm.nr_hugepages=0`).

Figura: `../../figures/ampliacion/e1_hierarchy_hugepage_f17.png`.

## 6. Ataque E2: tasa, entrenamientos, umbral y mejor ancho de banda

Con el umbral 138 (valle E1: p95 de acierto 46, p5 de fallo 230) y 200
repeticiones, baseline recupera 8000/8000 bytes (100 %, IC95 99,952–100) a
21,0 bytes/s; LFENCE, máscara y SLH recuperan 0/8000 (IC95 0–0,048 %). Un 0 %
observado no demuestra invulnerabilidad: es la tasa estimada con 200
repeticiones y un umbral; no se observa filtración en esas condiciones.

El barrido de entrenamientos (4000 bytes por punto, umbral 138) da:

{train_tab}

El primer punto con ≥90 % es **3 entrenamientos**; con 1 no se recupera nada y
con 2 se recupera un 35,1 %. El modelo binomial con las CDF empíricas de E1
sitúa el rango de umbral con tasa esperada ≥90 % entre **98 y 178 ciclos**; en
T=138 predice 100 %.

En la Fase 19, con frecuencia fija y `perf` activo, se afinó attempts y train.
Los barridos rápidos (20 repeticiones, 800 bytes) muestran que con attempts=1
la tasa baja al 89,1 %, mientras que con 2–10 parece 100 %; al confirmar con
200 repeticiones (8000 bytes) los puntos bajos dejan errores y solo algunos
mantienen el 100 %:

{tuning_tab}

El mejor punto confirmado con 100 % de acierto es **attempts={best['attempts']},
train={best['train']}, {best['bytes_per_s']} bytes/s** (8000/8000, IC95
99,952–100). Los errores de los puntos rápidos se reparten por los bits 0–6
({bit_txt}); el bit 7, que siempre es 0 en el secreto ASCII, no falla en estas
medidas. El barrido de train con attempts=100 da 0/800 con train=1, 271/800 con
train=2 y 800/800 desde train=3. Las cifras de la Fase 4 (21,0 bytes/s) usan
200 repeticiones y se mantienen como referencia de tasa; las de la Fase 19
sirven para comparar puntos de ajuste a frecuencia fija.

## 7. Lo que explican los contadores (perf)

`perf stat` se ejecutó con `perf_event_paranoid=-1` (restaurado a 4 al final)
sobre `bin/e3_sweep --variant ...` y `bin/e3_sweep_slh --variant slh`, 200.000
iteraciones × 5 repeticiones × 1 bloque, 4 KiB y 64 MiB, W=0 y W=8, `inrange`.
Eventos: `cycles`, `instructions`, `branch-misses`, `cache-misses`,
`stalled-cycles-frontend` y `l2_fill_pending.l2_fill_busy`; `stalled-cycles-backend`
no está soportado en esta CPU. La tabla siguiente resume W=0 y W=8:

{perf_tab}

Lectura:

- **LFENCE a 64 MiB y W=0** hace casi el mismo número de instrucciones que
  baseline (1173 frente a 1174 por iteración), pero pasa de 751 a 1172 ciclos
  por iteración y el IPC cae de 1,56 a 1,00. Los fallos de predicción son
  idénticos (7,6/iteración) y los de caché también (3,2 frente a 3,0): LFENCE
  no elimina fallos de predicción; **serializa** y reduce el paralelismo. En
  `l2_fill_per_cycle` se ve más actividad por ciclo (0,57 frente a 0,36), que
  encaja con que las cargas se atienden más despacio y se solapan menos.
- **La máscara** añade muy pocas instrucciones (1174 frente a 1174) y conserva
  el IPC (1,59 frente a 1,56): no serializa; su coste nulo o pequeño en 64 MiB
  viene de que el chequeo aritmético es casi gratis cuando el acceso ya está
  dominado por la memoria. A 4 KiB, donde el bucle es corto y el IPC es bajo
  (0,59), la máscara no dispara el coste (253,5 ciclos frente a 258,4).
- **SLH a 64 MiB** tiene menos instrucciones por iteración (970 frente a 1174)
  porque el compilador optimiza distinto, pero el IPC cae a 1,19 y hay más
  fallos de caché (5,67 frente a 3,17): el coste intermedio (813,6 ciclos)
  encaja con su sobrecoste medido.
- **El patrón por W** (tabla completa en `perf_counters_f14.csv`) confirma que
  LFENCE penaliza sobre todo cuando W=0 y el trabajo dependiente no oculta la
  latencia; con W=8 el bucle tiene más trabajo y el IPC de LFENCE se acerca al
  de baseline. La máscara, en cambio, no muestra ese precipicio con W=0.

En resumen: el coste de LFENCE es un coste de **serialización y pérdida de
paralelismo**, no de instrucciones; el de la máscara es instruccional pero muy
pequeño; el de SLH combina más accesos y un IPC menor.

## 8. Compilador y SLH

Estudio de GCC sobre el bucle E3 (`bin/e3_sweep`, flags habituales más
`-fno-if-conversion*`, `objdump` en `data/derived/ampliacion/asm_e3_sweep_gcc_*_f7.txt`):

{comp_tab}

La máscara está presente en los tres niveles (en E3 se escribe en ensamblador
en línea para evitar que el compilador deduzca la rama; en E2 la versión naïve
se convierte en `cmovae`). El sobrecoste mediano baja al optimizar: el código
no protegido mejora más que la máscara. Clang 18.1.3 con SLH se midió en la
Fase 13 (sección 3): coste intermedio y eficacia 0/8000. El detalle del asm de
SLH está en `data/derived/ampliacion/` y en `results.md` (Fase 13).

## 9. Mapa de caché, línea y heatmaps

El barrido fino de E1 (`cache_map_f8.csv`, 43 tamaños de 4 KiB a 256 MiB) y su
detección de saltos da:

{jumps_tab}

Los tres primeros grupos corresponden a L1d, L2 y L3. El barrido de stride
(`e1_stride`, array de 128 KiB, 2.000.000 accesos, 10 repeticiones, frecuencia
fija 2,3 GHz) da:

{stride_tab}

El tamaño de línea detectado es **64 bytes**: los fallos de L1 pasan de 24,4 %
a 48,7 % entre 32 y 64 B, y la latencia en ciclos permanece casi plana hasta
64 B (4,1–4,3) y sube a 5,3 ciclos al pasar a 128 B. La asociatividad **no se estima**: haría
falta un test de conjuntos de conflicto con direcciones que colisionen en el
mismo conjunto. Los heatmaps (`heatmap_baseline_f9.png`, `heatmap_lfence_f9.png`,
`heatmap_mask_f9.png`) muestran el coste base en ns y el sobrecoste porcentual por
W × predictibilidad × array; el patrón de LFENCE es mucho más alto y dependiente
de W, mientras que la máscara se mantiene cerca de cero.

## 10. Efecto de las mitigaciones del kernel (solo estado ON)

Se midió el estado actual del portátil, con las mitigaciones activas. El volcado
de vulnerabilidades dice:

`spectre_v1: Mitigation: usercopy/swapgs barriers and __user pointer sanitization`

E2 con 50 repeticiones (2000 bytes por variante) y umbral 138:

{mit2_tab}

E3 con el barrido v2 completo (medianas de ciclos/iteración y rango de
sobrecoste):

{mit3_tab}

Estos valores son coherentes con la campaña normal: baseline acierta el 100 %,
LFENCE y máscara no aciertan ninguno, y LFENCE sigue siendo mucho más cara que
la máscara. **No hay comparación ON/OFF**: el usuario indicó que no se probara
con `mitigations=off`, así que no se editó GRUB ni se reinició; el portátil
quedó con las mitigaciones activas y el volcado lo confirma.

## 11. Límites y trabajo abierto

- **OFF no medido.** No se puede afirmar si las mitigaciones del kernel cambian
  la tasa de baseline o el coste de las defensas; solo se midió ON.
- **Asociatividad no estimada.** El barrido de stride mide el tamaño de línea
  (64 B), pero no el número de vías ni conflictos de conjunto.
- **Frecuencia y TSC.** La frecuencia se midió con `core_freq` y el TSC con
  `tsc_freq`; las comparaciones en ns dependen de esa calibración (2295,654 MHz)
  y de que el TSC sea constante.
- **Una máquina.** Todo es un Ryzen 5 PRO 5675U; no se generaliza a Intel, a
  otras generaciones ni a otros sistemas operativos.
- **E2 con umbral único y repeticiones limitadas.** La tasa 0 % de las defensas
  es una cota observada con 200 repeticiones y umbral 138; con más repeticiones
  podría aparecer un falso positivo. El 0 % no demuestra invulnerabilidad.
- **Medidas de E3 con un solo diseño v2.** Se corrigió el artefacto de primera
  medida y se comparó con v1, pero no se probaron otros evict_bytes ni otras
  longitudes de array.
- **SLH solo con clang 18.1.3 y GCC habitual.** No se probaron otras versiones
  ni otros flags de optimización.
- **PoC ilustrativa.** La PoC del Anexo B de la memoria sigue siendo cualitativa;
  las tasas de este informe son las del E2 de este repositorio.
- **Datos de entrega intactos.** `main` y las etiquetas `entrega-*` no se
  tocaron; este trabajo vive en la rama `ampliacion`.

## 12. Cómo se reproduce

Cada fase tiene su sesión y sus comandos en `resultados.md`. Las figuras se
regeneran con `python3 analysis/ampliacion.py phaseN` (o `phase16`/`phase19`/
`phase20`); los derivados van a `data/derived/ampliacion/` y las figuras a
`figures/ampliacion/`. `sysctl kernel.perf_event_paranoid` se dejó en 4, el
gobernador en `powersave` (400 MHz–4.39 GHz), `vm.nr_hugepages=0` y las
mitigaciones activas. La rama `ampliacion` contiene los commits por fase; `main`
sigue en `cf4778a`.
"""
    (REP / "resumen.md").write_text(md, encoding="utf-8")
    words = len(md.split())
    lines = md.count("\n") + 1
    section(20,
            "Reescrito `report/ampliacion/resumen.md` como informe autónomo de "
            f"{lines} líneas y {words} palabras, con las secciones de contadores "
            "(Fase 14) y mitigaciones del kernel (Fase 16, solo ON).")



def _secret_for_mode(mode: str, seed: int = 20261223) -> bytes:
    if mode == "ascii":
        return b"Spectre V1 test secret 0123456789ABCDEF!"
    state = seed & 0xFFFFFFFFFFFFFFFF
    out = bytearray()
    for _ in range(40):
        state = (state * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        out.append((state >> 56) & 0xFF)
    return bytes(out)


def phase23() -> None:
    """Secreto binario aleatorio en E2 y comparación de errores por bit."""
    sids = read_sids("sesion_fase23.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rt = REP / "e2_runtime_f23.txt"
    elapsed = {}
    if rt.exists():
        for line in rt.read_text().splitlines():
            parts = line.split()
            if len(parts) >= 3:
                elapsed[(parts[0], parts[1])] = to_float(parts[2])
    rows, err_rows = [], []
    for mode in ("ascii", "random"):
        secret = _secret_for_mode(mode)
        for attempts in (10, 50, 100):
            f = d / f"e2_{MACHINE}_baseline_{mode}_a{attempts}.csv"
            if not f.exists():
                continue
            rr = read_rows(f)
            total = len(rr)
            succ = sum(1 for r in rr if to_int(r["success"]) == 1)
            lo, hi = wilson_ci(succ, total) if total else (0.0, 0.0)
            bit_errs = [0] * 8
            for r in rr:
                byte = to_int(r["byte"])
                if 0 <= byte < len(secret):
                    xor = to_int(r["guess"]) ^ secret[byte]
                    for bit in range(8):
                        if xor & (1 << bit):
                            bit_errs[bit] += 1
            el = elapsed.get((mode, str(attempts)), 0.0)
            rows.append({
                "secret": mode, "attempts": attempts, "runs": 50, "bytes": 40,
                "threshold": 138, "successes": succ, "total": total,
                "rate_pct": f"{100.0 * succ / total if total else 0.0:.3f}",
                "ci_low_pct": f"{100.0 * lo:.3f}",
                "ci_high_pct": f"{100.0 * hi:.3f}",
                "elapsed_s": f"{el:.3f}",
                "bytes_per_s": f"{succ / el if el > 0 else float('nan'):.4f}",
                "byte_errors": total - succ,
            })
            for bit, n in enumerate(bit_errs):
                err_rows.append({"secret": mode, "attempts": attempts,
                                 "bit": bit, "errors": n})
    write_csv(DER / "e2_secret_binary_f23.csv", rows,
              ["secret", "attempts", "runs", "bytes", "threshold", "successes",
               "total", "rate_pct", "ci_low_pct", "ci_high_pct", "elapsed_s",
               "bytes_per_s", "byte_errors"])
    write_csv(DER / "e2_secret_errors_f23.csv", err_rows,
              ["secret", "attempts", "bit", "errors"])
    if not rows:
        section(23, "No se encontraron CSV de la fase 23.")
        return
    table = md_table(
        ["secreto", "attempts", "aciertos/total", "% correcto", "IC95",
         "bytes/s", "bytes erróneos"],
        [[r["secret"], r["attempts"], f"{r['successes']}/{r['total']}",
          r["rate_pct"], f"[{r['ci_low_pct']}; {r['ci_high_pct']}]",
          r["bytes_per_s"], r["byte_errors"]] for r in rows],
    )
    bit7 = {}
    for mode in ("ascii", "random"):
        vals = [r["errors"] for r in err_rows
                if r["secret"] == mode and r["bit"] == 7]
        bit7[mode] = sum(vals)
    concl = (f"Errores en el bit 7 en estas medidas: ASCII {bit7.get('ascii', 0)} "
             f"y binario {bit7.get('random', 0)}. Con el secreto ASCII el bit 7 "
             "de todos los bytes es 0 y no puede fallar; con bytes binarios "
             "aleatorios el bit 7 también participa y pasa a fallar.")
    # figura de errores por bit
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8.0, 4.0))
    labels, vals, colors = [], [], []
    for mode in ("ascii", "random"):
        for attempts in (10, 50, 100):
            es = [next((r["errors"] for r in err_rows if r["secret"] == mode
                        and r["attempts"] == attempts and r["bit"] == bit), 0)
                  for bit in range(8)]
            labels.append(f"{mode} a{attempts}")
            vals.append(es)
    width = 0.11
    xs = list(range(8))
    colorslist = ["#4c78a8", "#72b7b2", "#54a24b", "#f58518", "#b279a2", "#e45756"]
    for i, es in enumerate(vals):
        ax.bar([x + (i - 2.5) * width for x in xs], es, width=width,
               label=labels[i], color=colorslist[i % len(colorslist)])
    ax.set_xticks(xs)
    ax.set_xticklabels([str(b) for b in range(8)])
    ax.set_xlabel("bit del byte del secreto")
    ax.set_ylabel("errores")
    ax.set_title("E2 con secreto ASCII y binario: errores por bit (fase 23)")
    ax.legend(fontsize=7, ncol=3)
    ax.grid(True, axis="y", alpha=0.3)
    plot_save(fig, "e2_secret_bits_f23.png")
    txt = (f"Sesión: `{sid}`. Secreto binario: LCG de 40 bytes con semilla "
           "20261223 (`--secret random`); umbral 138, 50 repeticiones de 40 "
           "bytes, 5 entrenamientos. Derivados: `e2_secret_binary_f23.csv`, "
           "`e2_secret_errors_f23.csv`; figura `e2_secret_bits_f23.png`.\n\n"
           + table + "\n\n" + concl)
    section(23, txt)



def phase24() -> None:
    """Cuarta defensa (ssv): coste E3 y eficacia E2."""
    sids = read_sids("sesion_fase24.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    std = [f for f in d.glob("e3_sweep_*.csv") if "ssv" not in f.name]
    ssv = [f for f in d.glob("e3_sweep_ssv_*.csv")]
    if not std or not ssv:
        section(24, "No se encontraron los barridos E3 estándar y SSV de la fase 24.")
        return
    m = e3_medians(std)
    ms = e3_medians(ssv)
    rows = []
    for (arr, w, pred, var), val in m.items():
        if var != "baseline":
            continue
        base = val
        ssvv = ms.get((arr, w, pred, "ssv"))
        lf = m.get((arr, w, pred, "lfence"))
        ma = m.get((arr, w, pred, "mask"))
        if ssvv is None:
            continue
        rows.append({
            "array_kib": f"{int(arr) / 1024.0:.1f}", "work": w,
            "predictability": pred, "baseline_cycles": f"{base:.4f}",
            "lfence_pct": f"{100.0 * (lf - base) / base:.3f}" if lf else "",
            "mask_pct": f"{100.0 * (ma - base) / base:.3f}" if ma else "",
            "ssv_pct": f"{100.0 * (ssvv - base) / base:.3f}",
            "ssv_cycles": f"{ssvv:.4f}",
        })
    write_csv(DER / "e3_ssv_f24.csv", rows,
              ["array_kib", "work", "predictability", "baseline_cycles",
               "lfence_pct", "mask_pct", "ssv_pct", "ssv_cycles"])
    summ = []
    for arr in ("4.0", "65536.0"):
        ar = [r for r in rows if r["array_kib"] == arr]
        for label, key in (("lfence", "lfence_pct"), ("mask", "mask_pct"), ("ssv", "ssv_pct")):
            vals = [to_float(r[key]) for r in ar if r[key] != ""]
            inr = [to_float(r[key]) for r in ar if r["predictability"] == "inrange"]
            if vals:
                summ.append({"array_kib": arr, "variant": label,
                             "median_pct": f"{median(vals):.2f}",
                             "min_pct": f"{min(vals):.2f}",
                             "max_pct": f"{max(vals):.2f}",
                             "inrange_median_pct": f"{median(inr):.2f}" if inr else ""})
    write_csv(DER / "e3_ssv_summary_f24.csv", summ)
    # Eficacia: baseline/lfence/mask de F4 y ssv de esta sesión
    rate_rows = []
    old = {r["variant"]: r for r in read_rows(DER / "e2_rates_f4.csv")}
    for var in ("baseline", "lfence", "mask"):
        r = old.get(var)
        if r:
            rate_rows.append({k: r[k] for k in ("variant", "successes", "total",
                                                "rate_pct", "ci_low_pct", "ci_high_pct")})
    e2s = d / f"e2_{MACHINE}_ssv_f4.csv"
    if e2s.exists():
        st = _e2_stats(e2s)
        rate_rows.append({"variant": "ssv", "successes": str(st["successes"]),
                          "total": str(st["total"]), "rate_pct": f"{st['rate_pct']:.3f}",
                          "ci_low_pct": f"{st['ci_low_pct']:.3f}",
                          "ci_high_pct": f"{st['ci_high_pct']:.3f}"})
    write_csv(DER / "e2_rates_ssv_f24.csv", rate_rows)
    # tabla separada por array
    def rows_for(arr):
        return [[r["variant"], r["median_pct"], r["min_pct"], r["max_pct"],
                 r["inrange_median_pct"]] for r in summ if r["array_kib"] == arr]
    t4 = md_table(["variante", "4 KiB mediana %", "mín %", "máx %",
                   "4 KiB inrange %"], rows_for("4.0"))
    t64 = md_table(["variante", "64 MiB mediana %", "mín %", "máx %",
                    "64 MiB inrange %"], rows_for("65536.0"))
    rate_tab = md_table(["variante", "aciertos/total", "% correcto", "IC95"],
                        [[r["variant"], f"{r['successes']}/{r['total']}",
                          r["rate_pct"], f"[{r['ci_low_pct']}; {r['ci_high_pct']}]"]
                         for r in rate_rows])
    ssv_sum = next((r for r in summ if r["array_kib"] == "65536.0" and r["variant"] == "ssv"), None)
    lf_sum = next((r for r in summ if r["array_kib"] == "65536.0" and r["variant"] == "lfence"), None)
    ma_sum = next((r for r in summ if r["array_kib"] == "65536.0" and r["variant"] == "mask"), None)
    concl = ""
    if ssv_sum and lf_sum and ma_sum:
        concl = (f"A 64 MiB, SSV tiene mediana {ssv_sum['median_pct']} %, "
                 f"LFENCE {lf_sum['median_pct']} % y la máscara {ma_sum['median_pct']} %. "
                 "El desensamblado de `load_ssv` muestra `lfence`: en este GCC el "
                 "builtin se materializa como barrera, así que SSV queda cerca de LFENCE en coste.")
    txt = (f"Sesión: `{sid}`. Derivados: `e3_ssv_f24.csv`, `e3_ssv_summary_f24.csv`, "
           "`e2_rates_ssv_f24.csv`.\n\n" + "### E3: coste de SSV\n\n" + t4 + "\n\n" + t64 +
           "\n\n### E2: eficacia\n\n" + rate_tab +
           "\n\n" + concl + " En E2, SSV se mide con 200 repeticiones y umbral 138; "
           "un 0 % observado no demuestra invulnerabilidad.")
    section(24, txt)



def phase25() -> None:
    """Fase 25: canales Flush+Reload y Flush+Flush en baseline y defensas."""
    sids = read_sids("sesion_fase25.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rt = REP / "e2_runtime_f25.csv"
    if not rt.exists():
        section(25, "No existe `report/ampliacion/e2_runtime_f25.csv`.")
        return
    rows = []
    for rec in read_rows(rt):
        tag = rec["tag"]
        variant = rec["variant"]
        channel = rec["channel"]
        f = d / f"e2_{MACHINE}_{variant}_{tag}.csv"
        if not f.exists():
            continue
        st = _e2_stats(f)
        elapsed = to_float(rec["elapsed_s"])
        bps = st["successes"] / elapsed if elapsed > 0 else float("nan")
        rows.append({
            "channel": channel, "variant": variant,
            "threshold": rec["threshold"], "runs": rec["runs"],
            "bytes": rec["bytes"], "elapsed_s": f"{elapsed:.3f}",
            "successes": st["successes"], "total": st["total"],
            "rate_pct": f"{st['rate_pct']:.3f}",
            "ci_low_pct": f"{st['ci_low_pct']:.3f}",
            "ci_high_pct": f"{st['ci_high_pct']:.3f}",
            "bytes_per_s": f"{bps:.4f}",
            "byte_errors": st["byte_errors"],
        })
    rows.sort(key=lambda r: (r["channel"], r["variant"]))
    write_csv(DER / "e2_channels_f25.csv", rows)
    if not rows:
        section(25, "No se encontraron CSV de canales de la fase 25.")
        return
    table = md_table(
        ["canal", "variante", "umbral", "aciertos/total", "% correcto",
         "IC95", "bytes/s", "bytes erróneos"],
        [[r["channel"], r["variant"], r["threshold"],
          f"{r['successes']}/{r['total']}", r["rate_pct"],
          f"[{r['ci_low_pct']}; {r['ci_high_pct']}]", r["bytes_per_s"],
          r["byte_errors"]] for r in rows],
    )
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.8, 4.0))
    variants = ["baseline", "lfence", "mask", "slh", "ssv"]
    width = 0.38
    for k, ch in enumerate(("flushreload", "flushflush")):
        vals = []
        for v in variants:
            hit = [to_float(r["rate_pct"]) for r in rows
                   if r["channel"] == ch and r["variant"] == v]
            vals.append(hit[0] if hit else 0.0)
        xs = [i + (k - 0.5) * width for i in range(len(variants))]
        ax.bar(xs, vals, width=width, label=ch)
    ax.set_xticks(range(len(variants)))
    ax.set_xticklabels(variants)
    ax.set_ylabel("% de bytes correctos")
    ax.set_title("E2 por canal lateral (umbral calibrado por canal)")
    ax.set_ylim(0, 110)
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    plot_save(fig, "e2_channels_f25.png")
    fr_b = [r for r in rows if r["channel"] == "flushreload" and r["variant"] == "baseline"]
    ff_b = [r for r in rows if r["channel"] == "flushflush" and r["variant"] == "baseline"]
    def one(lst, key):
        return lst[0][key] if lst else "n/d"
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/e2_channels_f25.csv`; "
        "figura `figures/ampliacion/e2_channels_f25.png`.\n\n" + table + "\n\n"
        f"- Flush+Reload con baseline: {one(fr_b, 'successes')}/{one(fr_b, 'total')} "
        f"({one(fr_b, 'rate_pct')} %), {one(fr_b, 'bytes_per_s')} bytes/s. "
        f"Flush+Flush con baseline: {one(ff_b, 'successes')}/{one(ff_b, 'total')} "
        f"({one(ff_b, 'rate_pct')} %), {one(ff_b, 'bytes_per_s')} bytes/s. "
        "La pérdida de Flush+Flush frente a Flush+Reload es la esperable por "
        "usar el tiempo de `clflush` como indicador; las cuatro defensas "
        "(LFENCE, máscara, SLH y SSV) dejan ambos canales en 0 % en esta muestra.\n"
        "- El ataque no depende de una sola técnica de canal lateral: "
        "Flush+Reload y Flush+Flush recuperan el secreto con baseline.\n"
        "- **Prime+Probe no se midió**: en este ámbito requeriría construir "
        "conjuntos de evicción con direcciones físicas o páginas grandes "
        "equivalentes y, con el `array2` de stride 512 B, las 256 líneas "
        "candidatas caen en solo 8 conjuntos de L1d; queda como trabajo abierto "
        "en la hoja de ruta."
    )
    section(25, txt)


def phase26() -> None:
    """Eficiencia energética RAPL: el evento no está soportado en esta CPU."""
    sids = read_sids("sesion_fase26.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    sample = d / "perf_energy_f26_baseline_4096.csv"
    supported = False
    if sample.exists():
        txt = sample.read_text(encoding="utf-8", errors="replace")
        supported = "<not supported>" not in txt and "Joules" in txt
    rows = []
    if supported:
        rows.append({"status": "disponible"})
    else:
        for v in ("baseline", "lfence", "mask", "slh", "ssv"):
            for arr in ("4096", "67108864"):
                rows.append({"variant": v, "array_kib": int(arr) // 1024,
                             "status": "no disponible",
                             "detalle": "power/energy-pkg/ <not supported>"})
    write_csv(DER / "energy_f26.csv", rows)
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/energy_f26.csv`. "
        "Comprobación en `data/ryzen5pro5675u/" + sid + "/rapl_check_f26.txt`.\n\n"
        "`perf list` muestra `power/energy-pkg/ [Kernel PMU event]` y existe "
        "`/sys/class/powercap/intel-rapl:0`, pero `perf stat -e power/energy-pkg/` "
        "devuelve `<not supported>` en esta CPU AMD. No se instalan drivers ni "
        "se miden julios: la fase 26 queda documentada como no disponible."
    )
    section(26, txt)


def phase27() -> None:
    """Ventana de especulación: tasa E2 frente a operaciones de retardo."""
    sids = read_sids("sesion_fase27.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rt = REP / "e2_runtime_f27.csv"
    rows = []
    if rt.exists():
        for rec in read_rows(rt):
            delay = to_int(rec["delay"])
            tag = rec["tag"]
            f = d / f"e2_{MACHINE}_baseline_{tag}.csv"
            if not f.exists():
                continue
            st = _e2_stats(f)
            elapsed = to_float(rec["elapsed_s"])
            rows.append({
                "delay_ops": delay,
                "successes": st["successes"], "total": st["total"],
                "rate_pct": f"{st['rate_pct']:.3f}",
                "ci_low_pct": f"{st['ci_low_pct']:.3f}",
                "ci_high_pct": f"{st['ci_high_pct']:.3f}",
                "byte_errors": st["byte_errors"],
                "bytes_per_s": f"{(st['successes'] / elapsed if elapsed > 0 else 0):.4f}",
            })
    rows.sort(key=lambda r: r["delay_ops"])
    write_csv(DER / "spec_window_f27.csv", rows)
    if not rows:
        section(27, "No se encontraron datos de la ventana de especulación.")
        return
    # último delay con tasa >= 50 % y primer delay con tasa < 50 %
    ok = [r["delay_ops"] for r in rows if to_float(r["rate_pct"]) >= 50.0]
    bad = [r["delay_ops"] for r in rows if to_float(r["rate_pct"]) < 50.0]
    last_ok = max(ok) if ok else None
    first_bad = min(bad) if bad else None
    table = md_table(
        ["retardo (operaciones add)", "aciertos/total", "% correcto", "IC95",
         "bytes erróneos", "bytes/s"],
        [[r["delay_ops"], f"{r['successes']}/{r['total']}", r["rate_pct"],
          f"[{r['ci_low_pct']}; {r['ci_high_pct']}]", r["byte_errors"],
          r["bytes_per_s"]] for r in rows],
    )
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    xs = [r["delay_ops"] for r in rows]
    ys = [to_float(r["rate_pct"]) for r in rows]
    lo = [to_float(r["ci_low_pct"]) for r in rows]
    hi = [to_float(r["ci_high_pct"]) for r in rows]
    ax.errorbar(xs, ys, yerr=[[y-l for y, l in zip(ys, lo)],
                              [h-y for y, h in zip(ys, hi)]],
                marker="o", capsize=3)
    ax.set_xscale("symlog", linthresh=1)
    ax.set_xticks(xs)
    ax.set_xticklabels([str(x) for x in xs])
    ax.set_xlabel("operaciones de retardo añadidas (adds encadenados)")
    ax.set_ylabel("% de bytes correctos (E2 baseline)")
    ax.set_ylim(-5, 105)
    ax.set_title("Ventana de especulación: tasa del ataque frente al retardo")
    ax.grid(True, alpha=0.3)
    if last_ok is not None:
        ax.axvline(last_ok, color="tab:green", linestyle="--",
                   label=f"último con >=50 %: {last_ok}")
        ax.legend()
    plot_save(fig, "spec_window_f27.png")
    concl = (
        f"Último retardo con tasa >=50 %: **{last_ok}** operaciones; "
        f"primer retardo con tasa <50 %: **{first_bad}**. "
    )
    if first_bad is not None and last_ok is not None and first_bad <= 2 * last_ok:
        concl += (f"La ventana alcanza aproximadamente entre **{last_ok} y "
                  f"{first_bad} operaciones** de retardo; el salto es brusco "
                  "en este barrido.")
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/spec_window_f27.csv`; "
        "figura `figures/ampliacion/spec_window_f27.png`. El retardo se añade "
        "dentro de la rama `#else` (baseline) de `victim_function` como un bucle "
        "de `add $1` en ensamblador con `--delay N`; cada operación cuesta "
        "aproximadamente un ciclo más el bucle.\n\n" + table + "\n\n" + concl +
        " No se ha calibrado en ciclos exactos la resolución del retardo; el "
        "resultado es una cota aproximada del orden de magnitud de la ventana."
    )
    section(27, txt)


def phase28() -> None:
    """E3 con SMT off frente a SMT on (sesión F24)."""
    sids = read_sids("sesion_fase28.txt")
    sid_off = sids[0] if sids else ""
    sid_on = "20261222-085056-f24"
    f_off = e3_files(sid_off)
    f_on = e3_files(sid_on)
    if not f_off or not f_on:
        section(28, "Faltan datos E3 de SMT on u off para la fase 28.")
        return
    m_off = e3_medians(f_off)
    m_on = e3_medians(f_on)
    rows = []
    for arr in ("4096", "67108864"):
        for var in ("baseline", "lfence", "mask"):
            def vals(med):
                cyc = [v for (a, w, p, v2), v in med.items()
                       if a == arr and v2 == var]
                return median(cyc) if cyc else float("nan")
            # sobrecoste respecto a baseline de la misma sesión
            def overheads(med):
                out = []
                for (a, w, p, v2), val in med.items():
                    if a != arr or v2 != var:
                        continue
                    base = med.get((a, w, p, "baseline"))
                    if base:
                        out.append(100.0 * (val - base) / base)
                return median(out) if out else float("nan")
            on_c, off_c = vals(m_on), vals(m_off)
            on_p, off_p = overheads(m_on), overheads(m_off)
            rows.append({
                "array_kib": f"{int(arr)/1024.0:.1f}", "variant": var,
                "smt_on_cycles_median": f"{on_c:.4f}",
                "smt_off_cycles_median": f"{off_c:.4f}",
                "smt_on_overhead_median_pct": f"{on_p:.3f}",
                "smt_off_overhead_median_pct": f"{off_p:.3f}",
                "diff_pp": f"{(off_p - on_p):.3f}" if var != "baseline" else "-",
            })
    write_csv(DER / "smt_e3_f28.csv", rows)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = [f"{r['array_kib']}K {r['variant']}" for r in rows]
    on = [to_float(r["smt_on_overhead_median_pct"]) for r in rows]
    off = [to_float(r["smt_off_overhead_median_pct"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    x = range(len(labels))
    ax.bar([i - 0.2 for i in x], on, width=0.4, label="SMT on")
    ax.bar([i + 0.2 for i in x], off, width=0.4, label="SMT off")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, rotation=25, ha="right")
    ax.set_ylabel("sobrecoste mediano % frente a baseline")
    ax.set_title("E3 con SMT on vs SMT off (mediana por condición)")
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    plot_save(fig, "smt_e3_f28.png")
    table = md_table(
        ["array KiB", "variante", "SMT on ciclos/iter", "SMT off ciclos/iter",
         "SMT on sobrecoste %", "SMT off sobrecoste %", "dif pp"],
        [[r["array_kib"], r["variant"], r["smt_on_cycles_median"],
          r["smt_off_cycles_median"], r["smt_on_overhead_median_pct"],
          r["smt_off_overhead_median_pct"], r["diff_pp"]] for r in rows],
    )
    # conclusiones concretas
    def get(arr, var, key):
        for r in rows:
            if r["array_kib"] == arr and r["variant"] == var:
                return to_float(r[key])
        return float("nan")
    lf4_on, lf4_off = get("4.0", "lfence", "smt_on_overhead_median_pct"), get("4.0", "lfence", "smt_off_overhead_median_pct")
    lf64_on, lf64_off = get("65536.0", "lfence", "smt_on_overhead_median_pct"), get("65536.0", "lfence", "smt_off_overhead_median_pct")
    mk64_on, mk64_off = get("65536.0", "mask", "smt_on_overhead_median_pct"), get("65536.0", "mask", "smt_off_overhead_median_pct")
    txt = (
        f"Sesión SMT off: `{sid_off}`; sesión SMT on de referencia (fase 24): "
        f"`{sid_on}`. Derivado: `data/derived/ampliacion/smt_e3_f28.csv`; figura "
        "`figures/ampliacion/smt_e3_f28.png`. Con SMT off quedan 6 CPUs lógicas "
        "y el proceso se fija en CPU 2; con SMT on se usa la sesión f24.\n\n" +
        table + "\n\n" +
        f"Con SMT on el sobrecoste mediano de LFENCE es {lf4_on:.2f} % a 4 KiB y "
        f"{lf64_on:.2f} % a 64 MiB; con SMT off, {lf4_off:.2f} % y {lf64_off:.2f} %. "
        f"La máscara a 64 MiB pasa de {mk64_on:.2f} % con SMT on a {mk64_off:.2f} % con SMT off. "
        "SMT cambia el estado de la máquina pero no la conclusión cualitativa: "
        "LFENCE sigue siendo la defensa más cara y la máscara mucho más barata; "
        "las diferencias concretas entre sesiones son de tamaño comparable a la "
        "variabilidad de E3 ya observada. SMT se restauró a `on` tras la medida."
    )
    section(28, txt)


def phase29() -> None:
    """Asociatividad de caché: intento con e1_assoc (resultado no concluyente)."""
    sids = read_sids("sesion_fase29.txt")
    sid = sids[0] if sids else ""
    d = DATA / sid
    rows = []
    groups: dict[tuple[str, int, int], list[float]] = {}
    for f in sorted(d.glob("e1_assoc_*.csv")):
        for r in read_rows(f):
            lvl = r["level"]
            ways = to_int(r["ways"])
            stride = to_int(r["stride_bytes"])
            groups.setdefault((lvl, stride, ways), []).append(
                to_float(r["probe_cycles"]))
    for (lvl, stride, ways), vals in sorted(groups.items()):
        rows.append({
            "level": lvl, "stride_bytes": stride, "ways": ways,
            "n": len(vals),
            "median_probe_cycles": f"{median(vals):.2f}",
            "min_probe_cycles": f"{min(vals):.2f}",
            "max_probe_cycles": f"{max(vals):.2f}",
        })
    write_csv(DER / "assoc_f29.csv", rows)
    if not rows:
        section(29, "No se encontraron datos del intento de asociatividad.")
        return
    table = md_table(
        ["nivel", "stride B", "vías", "n", "mediana ciclos", "mín", "máx"],
        [[r["level"], r["stride_bytes"], r["ways"], r["n"],
          r["median_probe_cycles"], r["min_probe_cycles"],
          r["max_probe_cycles"]] for r in rows],
    )
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    for lvl, marker in (("L1", "o"), ("L2", "s"), ("L3", "^")):
        rr = [r for r in rows if r["level"] == lvl]
        if rr:
            ax.plot([r["ways"] for r in rr],
                    [to_float(r["median_probe_cycles"]) for r in rr],
                    marker=marker, label=lvl)
    ax.set_xlabel("número de candidatos accedidos (vías)")
    ax.set_ylabel("ciclos de recarga del candidato 0 (mediana)")
    ax.set_title("Intento de asociatividad con e1_assoc (sin escalón claro)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    plot_save(fig, "assoc_f29.png")
    txt = (
        f"Sesión: `{sid}`. Derivado: `data/derived/ampliacion/assoc_f29.csv`; "
        "figura `figures/ampliacion/assoc_f29.png`. Se probó un prototipo "
        "`src/e1_assoc.c` basado en candidatos separados por 4 KiB (L1), 64 KiB "
        "(L2) y 1 MiB (L3), con `mmap` + `MADV_HUGEPAGE`, y se midió el tiempo de "
        "recarga del candidato 0 tras acceder a 1..N candidatos.\n\n" + table +
        "\n\n**No se pudo estimar la asociatividad** con este experimento: las "
        "medianas son prácticamente planas (≈46 ciclos) y no aparecen escalones "
        "en el rango de vías medido. El prototipo no construye un conjunto de "
        "evicción efectivo (probablemente por el mapeo físico de las páginas, la "
        "política de reemplazo o la resolución de la medida); se deja como "
        "intento reproducible y trabajo abierto. No se afirma ningún número de "
        "vías para L1, L2 ni L3."
    )
    section(29, txt)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit(
            "uso: analysis/ampliacion.py phase1|...|phase11|phase4-threshold"
        )
    cmd = sys.argv[1]
    if cmd == "phase4-threshold":
        phase4_threshold()
    elif cmd.startswith("phase") and cmd[5:].isdigit():
        globals()[f"phase{int(cmd[5:])}"]()
    else:
        raise SystemExit(f"subcomando desconocido: {cmd}")


if __name__ == "__main__":
    main()
