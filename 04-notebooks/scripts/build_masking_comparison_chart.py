"""
Grafico del experimento de mascara de entrenamiento (RMBG-2.0) sobre el Templete Central (DJI):
PSNR sin mascara vs. con mascara, separado por region de la imagen (completa, solo edificio, solo
fondo), para Splatfacto y Nerfacto.

Lee las metricas por region que calcula analyze_masked_region_metrics.py
(00-auditoria/masking-comparison/edificio/). Dentro de cada tecnica las dos corridas se miden sobre
las mismas imagenes de evaluacion y a la misma resolucion; las dos tecnicas no son comparables
entre si (distinta cantidad de imagenes y resolucion).

Version anterior (hasta 12/2026): comparaba sobre la imagen completa unicamente, y la fila sin
mascara salia de otro conjunto de imagenes.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path(__file__).resolve().parents[2] / "00-auditoria" / "masking-comparison"
SRC = OUT_DIR / "edificio"
REGIONES = [("completa", "Imagen completa"), ("edificio", "Solo edificio"), ("fondo", "Solo fondo")]
TECNICAS = [("splatfacto", "Splatfacto"), ("nerfacto", "Nerfacto")]

datos = {t: {c: json.loads((SRC / f"{t}-{c}-mascara.json").read_text(encoding="utf-8")) for c in ("sin", "con")}
         for t, _ in TECNICAS}

with open(OUT_DIR / "masking_comparison.csv", "w", encoding="utf-8") as f:
    f.write("tecnica,entrenamiento,imagenes_eval,psnr_completa,psnr_edificio,psnr_fondo,ssim_completa,ssim_edificio,lpips_completa,lpips_edificio\n")
    for t, _ in TECNICAS:
        for c in ("sin", "con"):
            d = datos[t][c]
            f.write(f"{t},{c} mascara,{d['imagenes_eval']},"
                    + ",".join(f"{d[r]['psnr']['media']:.3f}" for r, _ in REGIONES) + ","
                    + ",".join(f"{d[r][m]['media']:.4f}" for m in ("ssim", "lpips") for r in ("completa", "edificio")) + "\n")

x = np.arange(len(REGIONES))
ancho = 0.36
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
for ax, (t, titulo) in zip(axes, TECNICAS):
    sin = [datos[t]["sin"][r]["psnr"]["media"] for r, _ in REGIONES]
    con = [datos[t]["con"][r]["psnr"]["media"] for r, _ in REGIONES]
    ax.bar(x - ancho / 2, sin, ancho, label="Sin máscara", color="#7f8c8d")
    ax.bar(x + ancho / 2, con, ancho, label="Con máscara de entrenamiento", color="#c0392b")
    for i, (a, b) in enumerate(zip(sin, con)):
        ax.text(i - ancho / 2, a + 0.3, f"{a:.2f}".replace(".", ","), ha="center", va="bottom", fontsize=9)
        ax.text(i + ancho / 2, b + 0.3, f"{b:.2f}".replace(".", ","), ha="center", va="bottom", fontsize=9)
    n = datos[t]["sin"]["imagenes_eval"]
    w, h = datos[t]["sin"]["resolucion_evaluada"]
    ax.set_title(f"{titulo} ({n} imágenes de evaluación, {w}×{h})", fontsize=10.5)
    ax.set_xticks(x)
    ax.set_xticklabels([e for _, e in REGIONES])
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_ylim(0, 31)
axes[0].set_ylabel("PSNR (dB) — más alto es mejor")
fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2, fontsize=9.5,
           bbox_to_anchor=(0.5, 0.94), frameon=False)
fig.suptitle("Templete Central (DJI): PSNR sin y con máscara de entrenamiento, por región de la imagen", fontsize=11.5)
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig(OUT_DIR / "masking_psnr_ssim_lpips_raw_vs_masked.png", dpi=150, bbox_inches="tight")
print("[OK]", OUT_DIR / "masking_psnr_ssim_lpips_raw_vs_masked.png")
