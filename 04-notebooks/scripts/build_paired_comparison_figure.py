"""Triptico Foto / Nerfacto / Splatfacto del experimento pareado (Cap. 5, 5.4.2, Figura 5.23).

Usa los renders de evaluacion que guardo ns-eval (foto | render, lado a lado) de las corridas pareadas
(mismas imagenes, mismas poses, misma resolucion para las dos tecnicas; semilla 42). La imagen elegida
es la de PSNR mediano de Nerfacto entre las de evaluacion, para que el ejemplo sea representativo.

  python build_paired_comparison_figure.py [sitio]        (por defecto: panteon)
Salida: 00-auditoria/fidelidad-geometrica/<carpeta del sitio>/dji/comparacion_pareado.jpg
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

RAIZ = Path(r"C:\nerfstudio_work\reentrenamiento-pareado\outputs")
AUD = Path(__file__).resolve().parents[2] / "00-auditoria" / "fidelidad-geometrica"
SITIOS = {"panteon": "03-panteon-asociacion-catalana", "templete": "02-templete-central",
          "paraguas": "01-paraguas-vicentelopez"}
SEMILLA = 42


def mitades(sitio, tecnica, arch):
    im = np.asarray(Image.open(RAIZ / f"{sitio}-pareado" / tecnica / f"seed{SEMILLA}" / "eval-renders" / arch)
                    .convert("RGB"), dtype=np.float32) / 255
    w = im.shape[1] // 2
    return im[:, :w], im[:, w:2 * w]


def psnr(a, b):
    return float(10 * np.log10(1.0 / max(float(((a - b) ** 2).mean()), 1e-12)))


sitio = sys.argv[1] if len(sys.argv) > 1 else "panteon"
archivos = sorted(p.name for p in (RAIZ / f"{sitio}-pareado" / "nerfacto" / f"seed{SEMILLA}" / "eval-renders")
                  .glob("eval_img_*.png"))
valores = [(psnr(*mitades(sitio, "nerfacto", a)), a) for a in archivos]
_, elegido = sorted(valores)[len(valores) // 2]
foto, nerf = mitades(sitio, "nerfacto", elegido)
foto_s, splat = mitades(sitio, "splatfacto", elegido)   # ns-eval guarda 959x539 en Splatfacto: se mide contra su propia mitad
fig, axs = plt.subplots(1, 3, figsize=(16, 3.6), constrained_layout=True)
for ax, img, tit in zip(axs, (foto, nerf, splat), (
        "Fotografía real",
        f"Nerfacto — PSNR {psnr(foto, nerf):.2f} dB".replace(".", ","),
        f"Splatfacto — PSNR {psnr(foto_s, splat):.2f} dB".replace(".", ","))):
    ax.imshow(img)
    ax.set_title(tit, fontsize=11)
    ax.set_xticks([])
    ax.set_yticks([])
out = AUD / SITIOS[sitio] / "dji" / "comparacion_pareado.jpg"
fig.savefig(out, dpi=130, bbox_inches="tight", pil_kwargs={"quality": 90})
print(sitio, elegido, f"({len(archivos)} imagenes de evaluacion)", "nerfacto", round(psnr(foto, nerf), 2),
      "splatfacto", round(psnr(foto_s, splat), 2))
print("[OK]", out)
