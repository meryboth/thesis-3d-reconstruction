"""Figura comparativa del experimento de render sobre el registro hibrido (H4, Cap. 5, 5.5.6).

Por edificio arma una grilla de 2 filas x 4 columnas: una vista de evaluacion del DJI y una de la
Insta360, cada una como fotografia real y como render de Splatfacto entrenado solo con DJI, solo con
Insta360 y con el hibrido (semilla 42). La vista de cada dispositivo es la de PSNR mediano del modelo
hibrido, para que el ejemplo sea representativo y no el mejor ni el peor caso. Usa los renders que
guardo ns-eval (foto | render, lado a lado) y metricas_por_imagen.json (analyze_hybrid_render.py).

  python build_hybrid_render_figure.py
Salida: 00-auditoria/hybrid-render/hybrid_render_comparacion_<sitio>.jpg
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

RAIZ = Path(r"C:\nerfstudio_work\h4-renders\outputs")
OUT = Path(__file__).resolve().parents[2] / "00-auditoria" / "hybrid-render"
SEMILLA = 42
VAR = [("dji", "Entrenado solo con DJI"), ("insta360", "Entrenado solo con Insta360"), ("hibrido", "Entrenado con el híbrido")]
FILAS = [("dji", "Vista del DJI"), ("insta360", "Vista de la Insta360")]


def corrida(sitio, var):
    return RAIZ / f"{sitio}-{var}" / "splatfacto" / f"seed{SEMILLA}"


def mitades(sitio, var, i):
    im = np.asarray(Image.open(corrida(sitio, var) / "eval-renders" / f"eval_img_{i:04d}.png").convert("RGB"))
    w = im.shape[1] // 2
    return im[:, :w], im[:, w:2 * w]


for sitio in ("templete", "panteon"):
    met = {v: json.loads((corrida(sitio, v) / "metricas_por_imagen.json").read_text())["imagenes"] for v, _ in VAR}
    fig, axs = plt.subplots(2, 4, figsize=(16, 5.8), constrained_layout=True)
    for f, (disp, etq_fila) in enumerate(FILAS):
        idx = [i for i, m in enumerate(met["hibrido"]) if m["dispositivo"] == disp]
        orden = sorted(idx, key=lambda i: met["hibrido"][i]["psnr"])
        i = orden[len(orden) // 2]
        foto, _ = mitades(sitio, "hibrido", i)
        celdas = [(foto, "Fotografía real")] + [
            (mitades(sitio, v, i)[1], f"{e}\nPSNR {met[v][i]['psnr']:.2f} dB".replace(".", ",")) for v, e in VAR]
        for c, (img, tit) in enumerate(celdas):
            ax = axs[f, c]
            ax.imshow(img)
            ax.set_title(tit, fontsize=10)
            ax.set_xticks([])
            ax.set_yticks([])
        axs[f, 0].set_ylabel(f"{etq_fila}\n({met['hibrido'][i]['imagen']})", fontsize=10)
        print(sitio, disp, met["hibrido"][i]["imagen"], {v: round(met[v][i]["psnr"], 2) for v, _ in VAR})
    out = OUT / f"hybrid_render_comparacion_{sitio}.jpg"
    fig.savefig(out, dpi=130, bbox_inches="tight", pil_kwargs={"quality": 90})
    print("[OK]", out)
