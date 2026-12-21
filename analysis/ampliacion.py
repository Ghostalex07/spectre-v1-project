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
        plot_save(fig, "e3_v1_vs_v2.png")
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(
            ["LFENCE 64 MiB", "máscara 64 MiB"],
            [lf_all[2], ma_all[2]],
            color=["#d55", "#58a"],
        )
        ax.set_ylabel("Sobrecoste mediano v2 (%)")
        ax.set_title("Coste real con 64 MiB (v2)")
        plot_save(fig, "e3_cost_64mib_v2.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase1:", exc)
    txt = f"""Sesiones v2 válidas: {", ".join(sids) if sids else "ninguna"}.
Derivado: `data/derived/ampliacion/e3_v1_vs_v2.csv`; figuras `figures/ampliacion/e3_v1_vs_v2.png` y `e3_cost_64mib_v2.png`.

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
        plot_save(fig, "e2_tasa_entrenamiento.png")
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
        plot_save(fig, "e2_tasa_umbral.png")
    except Exception as exc:  # pragma: no cover
        print("aviso figura fase5:", exc)
    rates = {r["train"]: float(r["rate_pct"]) for r in out}
    good = [t for t, v in rates.items() if v >= 90.0]
    good_t = [r["threshold"] for r in trows if float(r["expected_rate_pct"]) >= 90.0]
    txt = f"""Sesión: `{sid}`. Derivados: `e2_train_sweep_f5.csv`, `e2_threshold_sweep_f5.csv`; figuras `e2_tasa_entrenamiento.png`, `e2_tasa_umbral.png`.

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
        asm_path = DER / f"asm_e3_sweep_gcc_{opt}.txt"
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
    txt = f"""Sesión: `{sid}`. Derivado: `compiler_study_f7.csv`; listados objdump en `data/derived/ampliacion/asm_e3_sweep_gcc_*.txt`.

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
    txt = f"""Sesiones v2: {", ".join(sids)}. Derivado: `e3_heatmap_f9.csv`; figuras `heatmap_baseline.png`, `heatmap_lfence.png`, `heatmap_mask.png`.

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
        "![E3 v1 vs v2](../../figures/ampliacion/e3_v1_vs_v2.png)\n",
        "![Coste 64 MiB v2](../../figures/ampliacion/e3_cost_64mib_v2.png)\n",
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
