"""H4 -- datasets para medir el render sobre el registro hibrido DJI + Insta360 (diciembre 2026).

Parte del SfM hibrido con una camara compartida (run_hybrid_mapper_camera_sharing.py, condicion
"compartida"), que registro el 100 % (Templete) y el 99,9 % (Panteon) de las imagenes en un solo
modelo. Sobre ese mismo registro arma, por edificio, tres variantes de entrenamiento:

  dji        solo las imagenes del drone
  insta360   solo las imagenes de la camara 360
  hibrido    las dos juntas

Las tres comparten poses, intrinsecos, normalizacion de la escena, nube inicial y el MISMO conjunto
de evaluacion: 1 de cada 10 imagenes de cada dispositivo, apartadas del entrenamiento de las tres.
Lo unico que cambia entre variantes es que imagenes entran al entrenamiento.

Las imagenes (3840x2160) se copian reducidas a 960x540, con los intrinsecos x0,25, para entrenar con
downscale_factor=1 (la misma resolucion del reentrenamiento pareado). No se toca ninguna carpeta
original: solo se lee de dataset-clean y de h4-camaras; se escribe en C:\\nerfstudio_work\\h4-renders\\.

  python build_hybrid_render_datasets.py
"""
import json
import re
import subprocess
from pathlib import Path

from PIL import Image

RAIZ = Path(r"C:\nerfstudio_work")
OUT = RAIZ / "h4-renders" / "datasets"
IMAGEN = "ghcr.io/nerfstudio-project/nerfstudio:latest"
FACTOR = 0.25
SITIOS = {
    "templete": {"dji_max": 487, "modelo": RAIZ / "h4-camaras/templete/compartida/sparse/1",
                 "imagenes": RAIZ / "panteon-chacarita/templete-central/dataset-clean"},
    "panteon": {"dji_max": 608, "modelo": RAIZ / "h4-camaras/panteon/compartida/sparse/0",
                "imagenes": RAIZ / "panteon-chacarita/panteon-asociacion-catalana/dataset-clean"},
}
INTR = ("w", "h", "fl_x", "fl_y", "cx", "cy")


def n_frame(nombre):
    return int(re.search(r"(\d+)", Path(nombre).name).group(1))


def colmap_a_json(modelo, dst):
    """transforms.json y sparse_pc.ply con la utilidad de Nerfstudio, dentro del contenedor."""
    codigo = ("from pathlib import Path; from nerfstudio.process_data.colmap_utils import colmap_to_json; "
              "print(colmap_to_json(recon_dir=Path('/modelo'), output_dir=Path('/salida')))")
    subprocess.run(["docker", "run", "--rm", "-v", f"{modelo}:/modelo:ro", "-v", f"{dst}:/salida",
                    "--entrypoint", "python", IMAGEN, "-c", codigo], check=True)


def armar(sitio):
    s = SITIOS[sitio]
    dst = OUT / sitio
    (dst / "images").mkdir(parents=True, exist_ok=True)
    colmap_a_json(s["modelo"], dst)
    meta = json.loads((dst / "transforms.json").read_text())
    for k in INTR:
        if k in meta:
            meta[k] *= FACTOR
    meta["w"], meta["h"] = int(round(meta["w"])), int(round(meta["h"]))
    frames = sorted(meta["frames"], key=lambda f: f["file_path"])
    for fr in frames:
        nom = Path(fr["file_path"]).name
        if not (dst / "images" / nom).exists():
            im = Image.open(s["imagenes"] / nom).convert("RGB").resize((meta["w"], meta["h"]), Image.LANCZOS)
            im.save(dst / "images" / nom, quality=95)
        fr["file_path"] = f"images/{nom}"
    meta["frames"] = frames
    assert Image.open(dst / "images" / Path(frames[0]["file_path"]).name).size == (meta["w"], meta["h"])
    nombres = [f["file_path"] for f in frames]
    dji = [n for n in nombres if n_frame(n) <= s["dji_max"]]
    ins = [n for n in nombres if n_frame(n) > s["dji_max"]]
    ev = dji[5::10] + ins[5::10]                      # 1 de cada 10 de cada dispositivo
    tr = {"dji": [n for n in dji if n not in ev], "insta360": [n for n in ins if n not in ev]}
    tr["hibrido"] = tr["dji"] + tr["insta360"]
    info = {"sitio": sitio, "modelo": str(s["modelo"]), "registradas": len(nombres), "dji": len(dji), "insta360": len(ins),
            "resolucion": [meta["w"], meta["h"]], "eval": len(ev), "eval_dji": len([n for n in ev if n in dji]),
            "eval_insta360": len([n for n in ev if n in ins]), "train": {k: len(v) for k, v in tr.items()}}
    for var, lista in tr.items():
        m = dict(meta, train_filenames=lista, val_filenames=ev, test_filenames=ev)
        (dst / f"transforms_{var}.json").write_text(json.dumps(m, indent=1))
    (dst / "transforms.json").unlink()                # se entrena siempre con una variante explicita
    (dst / "origen.json").write_text(json.dumps(info, indent=1, ensure_ascii=False), encoding="utf-8")
    (dst / "eval_filenames.json").write_text(json.dumps(ev, indent=1))
    print(info)


if __name__ == "__main__":
    for sitio in SITIOS:
        armar(sitio)
