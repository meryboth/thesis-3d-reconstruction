"""PSNR / SSIM / LPIPS medidos SOLO sobre el edificio (dentro de la mascara RMBG-2.0), para el
experimento de mascara de entrenamiento del Templete Central (Cap. 5, 5.3.5-5.3.6, H2).

ns-eval compara el render contra la imagen completa, fondo incluido. Un modelo entrenado con
mascara nunca vio el fondo, asi que esa comparacion lo penaliza por algo que no se le pidio
reconstruir. Este script reusa los renders de evaluacion ya guardados por ns-eval
(eval_img_XXXX.png = ground truth | render, lado a lado) y recalcula las metricas:
  - completa:  toda la imagen (control: tiene que reproducir lo que informo ns-eval)
  - edificio:  solo los pixeles dentro de la mascara
  - fondo:     solo los pixeles fuera de la mascara (PSNR)
Definiciones dentro de la mascara:
  PSNR  = error cuadratico medio sobre los pixeles de la mascara.
  SSIM  = promedio del mapa de SSIM (ventana gaussiana 11, sigma 1,5) sobre los pixeles de la mascara.
  LPIPS = LPIPS (AlexNet) con el exterior de la mascara puesto en negro en las dos imagenes.
El conjunto de evaluacion es el de Nerfstudio (split por fraccion 0,9: los indices que no caen en
linspace), y la correspondencia render -> fotograma se verifica comparando la mitad izquierda del
render con la imagen del dataset.

  python analyze_masked_region_metrics.py <nombre> <carpeta_renders> <dataset_con_masks> [<nombre> ...]
Salida: 00-auditoria/masking-comparison/edificio/<nombre>.json y resumen.md
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from skimage.metrics import structural_similarity

import lpips

OUT = Path(__file__).resolve().parents[2] / "00-auditoria" / "masking-comparison" / "edificio"
_lp = lpips.LPIPS(net="alex", verbose=False).eval()


def psnr(a, b, m=None):
    e = (a - b) ** 2
    mse = e[m].mean() if m is not None else e.mean()
    return float(10 * np.log10(1.0 / max(mse, 1e-12)))


def lp(a, b):
    t = lambda x: torch.from_numpy(x).permute(2, 0, 1)[None].float() * 2 - 1  # noqa: E731
    with torch.no_grad():
        return float(_lp(t(a), t(b)))


def evaluar(nombre, renders, dataset):
    renders, dataset = Path(renders), Path(dataset)
    frames = sorted(json.loads((dataset / "transforms.json").read_text())["frames"], key=lambda f: f["file_path"])
    n = len(frames)
    i_eval = np.setdiff1d(np.arange(n), np.linspace(0, n - 1, int(np.ceil(n * 0.9)), dtype=int))
    archivos = sorted(renders.glob("eval_img_*.png"))
    assert len(archivos) == len(i_eval), f"{nombre}: {len(archivos)} renders vs {len(i_eval)} imagenes de eval"
    filas = []
    for arch, i in zip(archivos, i_eval):
        im = np.asarray(Image.open(arch).convert("RGB"), dtype=np.float32) / 255
        w = im.shape[1] // 2
        gt, pr = im[:, :w], im[:, w:2 * w]
        fr = frames[i]
        orig = np.asarray(Image.open(dataset / fr["file_path"]).convert("RGB").resize((w, im.shape[0]), Image.BILINEAR), dtype=np.float32) / 255
        desajuste = float(np.abs(orig - gt).mean())
        assert desajuste < 0.03, f"{nombre}: {arch.name} no corresponde a {fr['file_path']} ({desajuste:.3f})"
        m = np.asarray(Image.open(dataset / fr["mask_path"]).convert("L").resize((w, im.shape[0]), Image.NEAREST)) > 127
        _, mapa = structural_similarity(gt, pr, channel_axis=2, data_range=1.0, gaussian_weights=True, sigma=1.5,
                                        use_sample_covariance=False, full=True)
        mapa = mapa.mean(axis=2)
        m3 = m[..., None]
        fila = {"frame": fr["file_path"], "cobertura_mascara": round(float(m.mean()), 4),
                "completa": {"psnr": psnr(gt, pr), "ssim": float(mapa.mean()), "lpips": lp(gt, pr)}}
        if m.any():
            fila["edificio"] = {"psnr": psnr(gt, pr, m), "ssim": float(mapa[m].mean()), "lpips": lp(gt * m3, pr * m3)}
        if (~m).any():
            fila["fondo"] = {"psnr": psnr(gt, pr, ~m)}
        filas.append(fila)

    def prom(zona, k):
        v = [f[zona][k] for f in filas if zona in f]
        return {"media": round(float(np.mean(v)), 4), "desvio": round(float(np.std(v)), 4), "n": len(v)}

    res = {"nombre": nombre, "renders": str(renders), "dataset": str(dataset), "imagenes_eval": len(filas),
           "resolucion_evaluada": [int(w), int(im.shape[0])],
           "cobertura_mascara_media": round(float(np.mean([f["cobertura_mascara"] for f in filas])), 4),
           "completa": {k: prom("completa", k) for k in ("psnr", "ssim", "lpips")},
           "edificio": {k: prom("edificio", k) for k in ("psnr", "ssim", "lpips")},
           "fondo": {"psnr": prom("fondo", "psnr")}, "por_imagen": filas}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{nombre}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


def main(args):
    for i in range(0, len(args), 3):
        r = evaluar(*args[i:i + 3])
        print(r["nombre"], "n", r["imagenes_eval"], "res", r["resolucion_evaluada"], "cobertura", r["cobertura_mascara_media"])
        for z in ("completa", "edificio"):
            print(f"  {z:9s} PSNR {r[z]['psnr']['media']:.2f}  SSIM {r[z]['ssim']['media']:.3f}  LPIPS {r[z]['lpips']['media']:.3f}")
        print(f"  fondo     PSNR {r['fondo']['psnr']['media']:.2f}")
    todos = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*.json"))]
    f = lambda x, d: f"{x:.{d}f}".replace(".", ",")  # noqa: E731
    md = ["# Métricas de render solo sobre el edificio — Templete Central (DJI)", "",
          "Generado por `04-notebooks/scripts/analyze_masked_region_metrics.py`. Media sobre las imágenes de evaluación.", "",
          "| Corrida | Imágenes eval | Resolución | Máscara (% de la imagen) | PSNR completa | PSNR edificio | PSNR fondo | SSIM completa | SSIM edificio | LPIPS completa | LPIPS edificio |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in todos:
        md.append(f"| {r['nombre']} | {r['imagenes_eval']} | {r['resolucion_evaluada'][0]}×{r['resolucion_evaluada'][1]} | {f(100 * r['cobertura_mascara_media'], 1)} | "
                  f"{f(r['completa']['psnr']['media'], 2)} | {f(r['edificio']['psnr']['media'], 2)} | {f(r['fondo']['psnr']['media'], 2)} | "
                  f"{f(r['completa']['ssim']['media'], 3)} | {f(r['edificio']['ssim']['media'], 3)} | {f(r['completa']['lpips']['media'], 3)} | {f(r['edificio']['lpips']['media'], 3)} |")
    (OUT / "resumen.md").write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
