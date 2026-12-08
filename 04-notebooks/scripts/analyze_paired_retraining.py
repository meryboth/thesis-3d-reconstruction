"""Tabla de resultados del reentrenamiento pareado (run_paired_retraining.ps1): por edificio y
tecnica, media y desvio entre semillas de PSNR / SSIM / LPIPS medidos por ns-eval sobre el split
de evaluacion (las mismas 30 imagenes para las dos tecnicas en cada edificio).

  python analyze_paired_retraining.py [carpeta_outputs]
Salida: 00-auditoria/reentrenamiento-pareado/resultados.json, resultados.csv y resultados.md
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(r"C:\nerfstudio_work\reentrenamiento-pareado\outputs")
OUT = Path(__file__).resolve().parents[2] / "00-auditoria" / "reentrenamiento-pareado"
SITIOS = [("paraguas", "Los Paraguas (baja)"), ("templete", "Templete Central (media)"), ("panteon", "Panteón Asoc. Catalana (alta)")]
METODOS = ["nerfacto", "splatfacto"]
MET = ["psnr", "ssim", "lpips"]


def main():
    filas, res = [], {}
    for s, _ in SITIOS:
        for m in METODOS:
            for d in sorted((SRC / f"{s}-pareado" / m).glob("seed*")):
                if not (d / "eval.json").exists():
                    continue
                r = json.loads((d / "eval.json").read_text())["results"]
                c = json.loads((d / "corrida.json").read_text()) if (d / "corrida.json").exists() else {}
                filas.append({"sitio": s, "metodo": m, "semilla": int(d.name[4:]), **{k: r[k] for k in MET},
                              "minutos_train": c.get("minutos_train"), "iteraciones": c.get("iteraciones")})
    for s, _ in SITIOS:
        for m in METODOS:
            g = [f for f in filas if f["sitio"] == s and f["metodo"] == m]
            if g:
                res[f"{s}/{m}"] = {"corridas": len(g), "semillas": [f["semilla"] for f in g],
                                   **{k: {"media": round(float(np.mean([f[k] for f in g])), 4),
                                          "desvio": round(float(np.std([f[k] for f in g], ddof=1)), 4) if len(g) > 1 else None,
                                          "valores": [round(f[k], 4) for f in g]} for k in MET},
                                   "minutos_train_media": round(float(np.mean([f["minutos_train"] for f in g if f["minutos_train"]])), 1)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "resultados.json").write_text(json.dumps({"por_configuracion": res, "corridas": filas}, indent=1, ensure_ascii=False), encoding="utf-8")
    with open(OUT / "resultados.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    f = lambda x, d: "—" if x is None else f"{x:.{d}f}".replace(".", ",")  # noqa: E731
    md = ["# Reentrenamiento pareado Nerfacto vs. Splatfacto — media ± desvío entre semillas", "",
          "Generado por `04-notebooks/scripts/analyze_paired_retraining.py`. En cada edificio las dos técnicas usan las mismas imágenes, "
          "la misma resolución y las mismas 30 imágenes de evaluación; 30.000 iteraciones; métricas de `ns-eval` sobre el split de evaluación.", "",
          "| Edificio (complejidad) | Técnica | Corridas | PSNR (dB) | SSIM | LPIPS | Entrenamiento (min) |", "|---|---|---|---|---|---|---|"]
    for s, nom in SITIOS:
        for m in METODOS:
            r = res.get(f"{s}/{m}")
            if r:
                md.append(f"| {nom} | {m.capitalize()} | {r['corridas']} | {f(r['psnr']['media'], 2)} ± {f(r['psnr']['desvio'], 2)} | "
                          f"{f(r['ssim']['media'], 3)} ± {f(r['ssim']['desvio'], 3)} | {f(r['lpips']['media'], 3)} ± {f(r['lpips']['desvio'], 3)} | {f(r['minutos_train_media'], 0)} |")
    (OUT / "resultados.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
