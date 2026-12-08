"""H4 -- render sobre el registro hibrido DJI + Insta360: resumen de las 18 corridas.

Por edificio (Templete, Panteon) Splatfacto se entreno sobre el MISMO registro SfM de tres formas:
solo DJI, solo Insta360 y las dos juntas (hibrido), con tres semillas cada una
(run_hybrid_render_training.ps1; datasets de build_hybrid_render_datasets.py). Las tres variantes se
evaluan sobre el mismo conjunto apartado: 1 de cada 10 imagenes de cada dispositivo.

Ese conjunto mezcla vistas de los dos dispositivos, asi que la cifra global de ns-eval castiga a las
variantes de un solo dispositivo en las vistas del otro. Este script reusa los renders que guardo
ns-eval (eval_img_XXXX.png = imagen real | render, lado a lado) y recalcula PSNR / SSIM / LPIPS por
imagen, para separar:
  todas      el conjunto completo (control: tiene que reproducir eval.json)
  dji        solo las vistas de evaluacion del drone
  insta360   solo las vistas de evaluacion de la camara 360
Por celda informa media y desvio entre las tres semillas.

  python analyze_hybrid_render.py
Salida: 00-auditoria/hybrid-render/resultados.json y resumen.md
"""
import json
import re
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from skimage.metrics import structural_similarity

import lpips

RAIZ = Path(r"C:\nerfstudio_work\h4-renders")
OUT = Path(__file__).resolve().parents[2] / "00-auditoria" / "hybrid-render"
SITIOS = {"templete": 487, "panteon": 608}          # ultimo numero de fotograma del DJI
VARIANTES = ("dji", "insta360", "hibrido")
SEMILLAS = (42, 43, 44)
GRUPOS = ("todas", "dji", "insta360")
METRICAS = ("psnr", "ssim", "lpips")
_lp = lpips.LPIPS(net="alex", verbose=False).eval()


def n_frame(nombre):
    return int(re.search(r"(\d+)", Path(nombre).name).group(1))


def medir(gt, pr):
    mse = float(((gt - pr) ** 2).mean())
    t = lambda x: torch.from_numpy(x).permute(2, 0, 1)[None].float() * 2 - 1  # noqa: E731
    with torch.no_grad():
        lp = float(_lp(t(gt), t(pr)))
    ss = structural_similarity(gt, pr, channel_axis=2, data_range=1.0, gaussian_weights=True, sigma=1.5,
                               use_sample_covariance=False)
    return {"psnr": 10 * np.log10(1.0 / max(mse, 1e-12)), "ssim": float(ss), "lpips": lp}


def corrida(sitio, var, semilla):
    d = RAIZ / "outputs" / f"{sitio}-{var}" / "splatfacto" / f"seed{semilla}"
    cache = d / "metricas_por_imagen.json"
    if cache.exists():
        return json.loads(cache.read_text())
    ev = sorted(json.loads((RAIZ / "datasets" / sitio / "eval_filenames.json").read_text()))
    archivos = sorted((d / "eval-renders").glob("eval_img_*.png"))
    assert len(archivos) == len(ev), f"{d}: {len(archivos)} renders vs {len(ev)} imagenes de evaluacion"
    filas = []
    for arch, nom in zip(archivos, ev):
        im = np.asarray(Image.open(arch).convert("RGB"), dtype=np.float32) / 255
        w = im.shape[1] // 2
        gt, pr = im[:, :w], im[:, w:2 * w]
        # ns-eval guarda 959x539 (recorta un pixel): la correspondencia se verifica en miniatura
        mini = lambda x: np.asarray(x.convert("RGB").resize((96, 54)), dtype=np.float32) / 255  # noqa: E731
        dif = float(np.abs(mini(Image.open(RAIZ / "datasets" / sitio / nom))
                           - mini(Image.fromarray((gt * 255).astype(np.uint8)))).mean())
        assert dif < 0.02, f"{arch.name} no corresponde a {nom} ({dif:.3f})"
        filas.append({"imagen": Path(nom).name, "dispositivo": "dji" if n_frame(nom) <= SITIOS[sitio] else "insta360",
                      **medir(gt, pr)})
    oficial = json.loads((d / "eval.json").read_text())["results"]
    extra = json.loads((d / "corrida.json").read_text())
    res = {"sitio": sitio, "variante": var, "semilla": semilla, "minutos_train": extra.get("minutos_train"),
           "ns_eval": {k: oficial[k] for k in METRICAS}, "imagenes": filas}
    cache.write_text(json.dumps(res, indent=1))
    return res


def promedios(c):
    out = {}
    for g in GRUPOS:
        sel = [f for f in c["imagenes"] if g == "todas" or f["dispositivo"] == g]
        out[g] = {"n": len(sel), **{m: float(np.mean([f[m] for f in sel])) for m in METRICAS}}
    return out


def fmt(v, dec):
    return f"{v:.{dec}f}".replace(".", ",")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tabla, control = [], []
    for sitio in SITIOS:
        for var in VARIANTES:
            por_semilla = []
            for s in SEMILLAS:
                c = corrida(sitio, var, s)
                p = promedios(c)
                control.append((sitio, var, s, p["todas"]["psnr"], c["ns_eval"]["psnr"],
                                p["todas"]["ssim"], c["ns_eval"]["ssim"], p["todas"]["lpips"], c["ns_eval"]["lpips"]))
                por_semilla.append({"semilla": s, "minutos_train": c["minutos_train"], **p})
                print(sitio, var, s, {g: round(p[g]["psnr"], 2) for g in GRUPOS}, "ns-eval", round(c["ns_eval"]["psnr"], 2), flush=True)
            fila = {"sitio": sitio, "variante": var, "semillas": por_semilla}
            for g in GRUPOS:
                fila[g] = {"n": por_semilla[0][g]["n"],
                           **{m: {"media": float(np.mean([x[g][m] for x in por_semilla])),
                                  "desvio": float(np.std([x[g][m] for x in por_semilla], ddof=1))} for m in METRICAS}}
            tabla.append(fila)
    (OUT / "resultados.json").write_text(json.dumps(tabla, indent=1), encoding="utf-8")

    nombre = {"templete": "Templete Central", "panteon": "Panteón Asociación Catalana"}
    etq = {"dji": "Solo DJI", "insta360": "Solo Insta360", "hibrido": "Híbrido"}
    md = ["# H4 — render sobre el registro híbrido DJI + Insta360", "",
          "Generado por `04-notebooks/scripts/analyze_hybrid_render.py`. Splatfacto, 30 000 iteraciones, 960×540, "
          "media ± desvío de tres semillas (42, 43, 44). Las tres variantes de cada edificio comparten registro SfM "
          "y conjunto de evaluación (1 de cada 10 imágenes de cada dispositivo, fuera del entrenamiento).", ""]
    for sitio in SITIOS:
        filas = [f for f in tabla if f["sitio"] == sitio]
        md += [f"## {nombre[sitio]}", ""]
        for m, dec, tit in (("psnr", 2, "PSNR (dB)"), ("ssim", 3, "SSIM"), ("lpips", 3, "LPIPS")):
            md += [f"**{tit}**", "",
                   f"| Entrenamiento | Todas las vistas ({filas[0]['todas']['n']}) | Vistas DJI ({filas[0]['dji']['n']}) | Vistas Insta360 ({filas[0]['insta360']['n']}) |",
                   "|---|---|---|---|"]
            for f in filas:
                md.append(f"| {etq[f['variante']]} | " + " | ".join(
                    f"{fmt(f[g][m]['media'], dec)} ± {fmt(f[g][m]['desvio'], dec)}" for g in GRUPOS) + " |")
            md.append("")
    md += ["## Control", "",
           "Diferencia máxima entre las métricas recalculadas sobre todas las vistas y las que informó `ns-eval`: "
           f"PSNR {fmt(max(abs(c[3] - c[4]) for c in control), 3)} dB, SSIM {fmt(max(abs(c[5] - c[6]) for c in control), 4)}, "
           f"LPIPS {fmt(max(abs(c[7] - c[8]) for c in control), 4)}.", ""]
    (OUT / "resumen.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
