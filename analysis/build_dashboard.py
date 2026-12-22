#!/usr/bin/env python3
"""Genera report/ampliacion/dashboard.html autocontenido desde los CSV y figuras."""
from __future__ import annotations

import base64
import csv
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read_rows  # noqa: E402

DER = ROOT / "data" / "derived" / "ampliacion"
FIG = ROOT / "figures" / "ampliacion"
OUT = ROOT / "report" / "ampliacion" / "dashboard.html"


def table(name: str, headers: list[str], rows: list[dict], fields: list[str]) -> str:
    body = []
    for r in rows:
        cells = "".join(f"<td>{html.escape(str(r.get(f, '')))}</td>" for f in fields)
        body.append(f"<tr>{cells}</tr>")
    head = "".join(f"<th>{html.escape(h)}</th>" for h in headers)
    return f"<h3>{html.escape(name)}</h3><table><thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"


def img(name: str, caption: str) -> str:
    path = FIG / name
    if not path.exists():
        return f"<p class=missing>Falta {html.escape(name)}</p>"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"<figure><img alt=\"{html.escape(caption)}\" src=\"data:image/png;base64,{b64}\"><figcaption>{html.escape(caption)}</figcaption></figure>"


TABS = [
    ("resumen", "Resumen"), ("cache", "Caché"), ("coste", "Coste"),
    ("ataque", "Ataque E2"), ("perf", "Perf y compilador"),
    ("canales", "Línea y otros"),
    ("parte3", "Parte 3"),
]


def build(out_path: Path = OUT) -> Path:
    def rows(name):
        p = DER / name
        return read_rows(p) if p.exists() else []

    e3s = rows("e3_slh_summary_f13.csv")
    e2 = rows("e2_rates_f4.csv")
    e2s = rows("e2_rates_slh_f13.csv")
    freq = rows("f2_core_freq_summary.csv")
    perf = [r for r in rows("perf_counters_f14.csv")
            if r.get("work") == "0" and r.get("array_kib") in ("4", "65536")]
    jumps = rows("cache_map_jumps_f8.csv")
    comp = rows("compiler_study_f7.csv")
    stride = rows("stride_f18.csv")
    tune = rows("e2_tuning_f19.csv")
    tune_sel = [r for r in tune if r.get("label") == "confirm"]
    p3_secret = rows("e2_secret_binary_f23.csv")
    p3_ssv = rows("e3_ssv_summary_f24.csv")
    p3_channels = rows("e2_channels_f25.csv")
    p3_energy = rows("energy_f26.csv")
    p3_window = rows("spec_window_f27.csv")
    p3_smt = rows("smt_e3_f28.csv")
    p3_assoc = rows("assoc_f29.csv")

    tabs_html = "".join(
        f"<button class=tab onclick=\"showTab('{k}',this)\">{html.escape(t)}</button>"
        for k, t in TABS)
    sections = []
    sections.append(("resumen", f"""
<h2>Resumen</h2>
<p>Entrega congelada (memoria v17, presentación v10) y ampliación partes 1 y 2 (fases 0–30). Datos del Ryzen 5 PRO 5675U (Zen 3) y Ryzen 5 PRO 4650G (Zen 2).</p>
{table("E3 v2/SLH a 4 KiB y 64 MiB", ["variante", "4 KiB mediana %", "64 MiB mediana %", "64 MiB mín %", "64 MiB máx %"], e3s, ["variant", "overhead_4k_median_pct", "overhead_64m_median_pct", "overhead_64m_min_pct", "overhead_64m_max_pct"])}
{table("E2: tasa con IC95", ["variante", "aciertos/total", "%", "IC mín %", "IC máx %"], e2s, ["variant", "successes", "total", "rate_pct", "ci_low_pct", "ci_high_pct"])}
"""))
    sections.append(("cache", f"""
<h2>Caché (E1)</h2>
{img("cache_map_f8_f8.png" if False else "cache_map_f8.png", "Mapa fino de caché (fase 8)")}
{table("Saltos detectados", ["nivel", "de KiB", "a KiB", "antes ciclos", "después ciclos", "ratio"], jumps, ["level", "from_kib", "to_kib", "latency_before", "latency_after", "ratio"])}
{img("e1_hierarchy_hugepage_f17.png", "Jerarquía con páginas grandes garantizadas (fase 17)")}
{table("Frecuencia real", ["fase", "mediana GHz", "mín GHz", "máx GHz", "L1d ciclos TSC", "L1d ciclos núcleo"], freq, ["phase", "median_ghz", "min_ghz", "max_ghz", "l1d_tsc_cycles", "l1d_core_cycles"])}
"""))
    sections.append(("coste", f"""
<h2>Coste de mitigaciones (E3)</h2>
{img("e3_v1_vs_v2_f1.png", "E3 v1 frente a v2 (fase 1)")}
{img("e3_cost_64mib_v2_f1.png", "Coste a 64 MiB en v2 (fase 1)")}
{img("heatmap_lfence_f9.png", "Heatmap LFENCE (fase 9)")}
{img("heatmap_mask_f9.png", "Heatmap máscara (fase 9)")}
{table("Estudio de compilador GCC", ["compilador", "opt", "máscara", "mediana %", "mín %", "máx %"], comp, ["compiler", "opt", "mask_present", "median_overhead_pct", "min_overhead_pct", "max_overhead_pct"])}
"""))
    sections.append(("ataque", f"""
<h2>Ataque E2</h2>
{table("Tasa con umbral 138", ["variante", "aciertos/total", "%", "IC mín %", "IC máx %", "bytes/s"], e2, ["variant", "successes", "total", "rate_pct", "ci_low_pct", "ci_high_pct", "correct_bytes_per_s"])}
{table("E2 afinado (confirmación 200 runs)", ["attempts", "train", "s", "aciertos/total", "%", "bytes/s", "bytes erróneos"], tune_sel, ["attempts", "train", "elapsed_s", "successes", "total", "rate_pct", "bytes_per_s", "byte_errors"])}
{img("e2_tasa_entrenamiento_f5.png", "Tasa frente a entrenamientos (fase 5)")}
{img("e2_tasa_umbral_f5.png", "Tasa frente al umbral (fase 5)")}
"""))
    sections.append(("perf", f"""
<h2>Perf y compilador</h2>
{table("Contadores de hardware (W=0)", ["variante", "array KiB", "ciclos/iter", "instruc./iter", "IPC", "fallos pred./iter", "fallos caché/iter", "L2 fill/cycle"], perf, ["variant", "array_kib", "cycles_per_iter", "instr_per_iter", "ipc", "branch_misses_per_iter", "cache_misses_per_iter", "l2_fill_per_cycle"])}
"""))
    sections.append(("canales", f"""
<h2>Línea de caché y otros</h2>
{img("stride_f18.png", "Barrido de stride (fase 18)")}
{table("Stride", ["B", "ciclos/acceso", "fallos L1 %", "fallos/acceso"], stride, ["stride_bytes", "cycles_per_access", "l1_miss_pct", "cache_misses_per_access"])}
{img("frecuencia_termica_f10.png", "Frecuencia y temperatura (fase 10)")}
"""))

    sections.append(("parte3", f"""
<h2>Parte 3 — ampliación con privilegios II (fases 21–30)</h2>
<p>Secreto binario, SSV de GCC, canales Flush+Reload/Flush+Flush, ventana de especulación, SMT, RAPL (no soportado) e intento de asociatividad. Datos de <code>data/derived/ampliacion/</code>.</p>
<h3>Secreto binario (Fase 23)</h3>
{table("E2 con secreto ASCII y binario", ["secreto", "attempts", "runs", "aciertos/total", "% correcto", "IC95"], p3_secret, ["secret", "attempts", "runs", "successes", "total", "rate_pct"])}
{img("e2_secret_bits_f23.png", "Errores por bit con secreto ASCII y binario")}
<h3>SSV de GCC (Fase 24)</h3>
{table("SSV: coste E3", ["array KiB", "variante", "mediana %", "mín %", "máx %", "inrange %"], p3_ssv, ["array_kib", "variant", "median_pct", "min_pct", "max_pct", "inrange_median_pct"])}
<h3>Canales laterales (Fase 25)</h3>
{table("E2 por canal y variante", ["canal", "variante", "aciertos/total", "%", "IC95", "bytes/s"], p3_channels, ["channel", "variant", "successes", "total", "rate_pct", "ci_low_pct", "ci_high_pct", "bytes_per_s"])}
{img("e2_channels_f25.png", "Tasa de acierto por canal y variante")}
<h3>Ventana de especulación (Fase 27)</h3>
{table("E2 frente al retardo", ["retardo", "aciertos/total", "%", "IC95"], p3_window, ["delay_ops", "successes", "total", "rate_pct", "ci_low_pct", "ci_high_pct"])}
{img("spec_window_f27.png", "Tasa del ataque frente al retardo añadido")}
<h3>SMT (Fase 28)</h3>
{table("E3 con SMT ON y OFF", ["array KiB", "variante", "ON mediana %", "OFF mediana %", "diferencia pp"], p3_smt, ["array_kib", "variant", "smt_on_overhead_median_pct", "smt_off_overhead_median_pct", "diff_pp"])}
{img("smt_e3_f28.png", "Coste de E3 con SMT ON y OFF")}
<h3>RAPL (Fase 26) y asociatividad (Fase 29)</h3>
{table("RAPL", ["variante", "array KiB", "estado", "detalle"], p3_energy, ["variant", "array_kib", "status", "detalle"])}
{table("Asociatividad: intento", ["nivel", "stride B", "vías", "n", "mediana ciclos", "mín", "máx"], p3_assoc, ["level", "stride_bytes", "ways", "n", "median_probe_cycles", "min_probe_cycles", "max_probe_cycles"])}
{img("assoc_f29.png", "Intento de asociatividad: ciclos frente a vías")}
<p>RAPL no está soportado por perf en esta CPU AMD y la asociatividad no se pudo estimar con el prototipo (medianas planas); ambas cosas quedan documentadas.</p>
"""))

    css = """body{font-family:system-ui,Arial,sans-serif;margin:0;background:#f5f6f8;color:#1d2433}header{background:#14315c;color:#fff;padding:18px 24px}h1{margin:0;font-size:1.35rem}main{max-width:1100px;margin:0 auto;padding:18px}.tabs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}.tab{border:0;background:#d9e2ef;padding:8px 14px;border-radius:6px;cursor:pointer;font-size:.95rem}.tab.active{background:#14315c;color:#fff}section.tabpanel{display:none;background:#fff;border-radius:8px;padding:18px;box-shadow:0 1px 3px #0002}section.tabpanel.active{display:block}table{border-collapse:collapse;width:100%;margin:10px 0 18px;font-size:.86rem}th,td{border:1px solid #c9d2df;padding:4px 6px;text-align:right}th:first-child,td:first-child{text-align:left}th{background:#eef2f8}figure{margin:14px 0;text-align:center}figure img{max-width:100%;height:auto;border:1px solid #ddd}figcaption{font-size:.85rem;color:#444;margin-top:4px}.missing{color:#a00}"""
    js = "function showTab(id,btn){document.querySelectorAll('section.tabpanel').forEach(s=>s.classList.toggle('active',s.id===id));document.querySelectorAll('button.tab').forEach(b=>b.classList.toggle('active',b===btn));}window.onload=()=>{const b=document.querySelector('button.tab');if(b)b.click();};"
    section_html = "".join(
        f"<section id='{k}' class='tabpanel'>{body}</section>" for k, body in sections)
    out = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dashboard Spectre V1 — ampliación</title><style>{css}</style></head>
<body><header><h1>Spectre V1 — dashboard de resultados</h1><p>Entrega v17 + ampliación fases 0–30 · generado desde CSV y PNG locales</p></header>
<main><div class="tabs">{tabs_html}</div>{section_html}</main><script>{js}</script></body></html>"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    p = build()
    print(p)
