#!/usr/bin/env python3
"""Construye el paquete LaTeX autocontenido y comprueba que compila solo."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LATEX = ROOT / "report" / "latex"
ENTREGA = ROOT / "report" / "entrega"
DEST = ENTREGA / "memoria-latex"
ZIP = ENTREGA / "memoria-latex.zip"
PDF = ENTREGA / "memoria.pdf"


def used_figures(text: str) -> list[str]:
    names = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text)
    return sorted({name.strip() for name in names})


def run(command: list[str], cwd: Path) -> str:
    result = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        encoding="latin-1",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if result.returncode != 0:
        print(result.stdout)
        raise SystemExit(f"falló: {' '.join(command)}")
    return result.stdout


def main() -> None:
    ENTREGA.mkdir(parents=True, exist_ok=True)
    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / "figuras").mkdir(parents=True)

    source = (LATEX / "memoria.tex").read_text(encoding="utf-8")
    figures = used_figures(source)
    packaged = source.replace(
        r"\graphicspath{{../../figures/}}", r"\graphicspath{{figuras/}}"
    )
    if packaged == source:
        raise SystemExit("no se encontró \\graphicspath{{../../figures/}}")
    (DEST / "memoria.tex").write_text(packaged, encoding="utf-8")

    for name in ("referencias.bib", "llncs.cls", "splncs04.bst"):
        shutil.copy2(LATEX / name, DEST / name)
    for name in figures:
        origin = ROOT / "figures" / name
        if not origin.is_file():
            raise SystemExit(f"falta la figura {origin}")
        shutil.copy2(origin, DEST / "figuras" / name)

    readme = """Paquete de la memoria — Spectre V1

Contenido: memoria.tex, referencias.bib, llncs.cls, splncs04.bst y figuras/.
No se incluyen ficheros auxiliares de LaTeX.

Compilación local:
  pdflatex memoria
  bibtex memoria
  pdflatex memoria
  pdflatex memoria

Overleaf: subir este ZIP, seleccionar pdfLaTeX y memoria.tex como documento
principal. La estructura es plana: memoria.tex está en la raíz del ZIP.
"""
    (DEST / "LEEME.txt").write_text(readme, encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="memoria-entrega-") as tmp_name:
        tmp = Path(tmp_name)
        shutil.copytree(DEST, tmp, dirs_exist_ok=True)
        run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "memoria.tex"],
            tmp,
        )
        run(["bibtex", "memoria"], tmp)
        run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "memoria.tex"],
            tmp,
        )
        run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "memoria.tex"],
            tmp,
        )
        log = (tmp / "memoria.log").read_text(encoding="utf-8", errors="replace")
        if (
            "There were undefined references" in log
            or "Citation" in log
            and "undefined" in log
        ):
            raise SystemExit("el PDF del paquete tiene referencias o citas indefinidas")
        shutil.copy2(tmp / "memoria.pdf", PDF)

    with zipfile.ZipFile(ZIP, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in (
            "memoria.tex",
            "referencias.bib",
            "llncs.cls",
            "splncs04.bst",
            "LEEME.txt",
        ):
            archive.write(DEST / name, name)
        for name in figures:
            archive.write(DEST / "figuras" / name, f"figuras/{name}")

    print(f"directorio: {DEST}")
    print(f"PDF: {PDF}")
    print(f"ZIP: {ZIP}")
    print(f"figuras incluidas: {', '.join(figures)}")


if __name__ == "__main__":
    main()
