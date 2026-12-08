"""Graficos del experimento de render sobre el registro hibrido DJI + Insta360 (H4, Cap. 5, 5.5).

Un grafico por edificio: PSNR de Splatfacto entrenado solo con DJI, solo con Insta360 y con las dos
(hibrido), medido sobre las vistas de evaluacion de cada dispositivo y sobre todas. Barras = media de
tres semillas; bigotes = desvio. Lee 00-auditoria/hybrid-render/resultados.json
(analyze_hybrid_render.py).

  python build_hybrid_render_chart.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

DIR = Path(__file__).resolve().parents[2] / "00-auditoria" / "hybrid-render"
TITULO = {"templete": "Templete Central", "panteon": "Panteón Asociación Catalana"}
VAR = [("dji", "Entrenado solo con DJI", "#2c7fb8"), ("insta360", "Entrenado solo con Insta360", "#e08a2e"),
       ("hibrido", "Entrenado con el híbrido", "#2e8b57")]
GRUPOS = [("dji", "Vistas del DJI"), ("insta360", "Vistas de la Insta360"), ("todas", "Todas las vistas")]

tabla = json.loads((DIR / "resultados.json").read_text(encoding="utf-8"))
x = np.arange(len(GRUPOS))
ancho = 0.26
for sitio, titulo in TITULO.items():
    filas = {f["variante"]: f for f in tabla if f["sitio"] == sitio}
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for k, (var, etq, color) in enumerate(VAR):
        med = [filas[var][g]["psnr"]["media"] for g, _ in GRUPOS]
        des = [filas[var][g]["psnr"]["desvio"] for g, _ in GRUPOS]
        pos = x + (k - 1) * ancho
        ax.bar(pos, med, ancho, yerr=des, capsize=3, label=etq, color=color, error_kw={"linewidth": 1})
        for p, m in zip(pos, med):
            ax.text(p, m + 0.5, f"{m:.2f}".replace(".", ","), ha="center", va="bottom", fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{e} ({filas['dji'][g]['n']})" for g, e in GRUPOS])
    ax.set_ylabel("PSNR (dB) — más alto es mejor")
    ax.set_ylim(0, 31)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    ax.legend(loc="upper center", ncol=3, fontsize=9, frameon=False, bbox_to_anchor=(0.5, 1.12))
    fig.suptitle(f"{titulo}: PSNR de Splatfacto según las imágenes de entrenamiento, por vistas de evaluación",
                 fontsize=11, y=1.02)
    fig.tight_layout()
    out = DIR / f"hybrid_render_psnr_{sitio}.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print("[OK]", out)
