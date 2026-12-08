"""Arma los tres datasets del reentrenamiento pareado Nerfacto vs. Splatfacto (revision de diciembre 2026).

Objetivo: que las dos tecnicas entrenen y se evaluen en las mismas condiciones en cada edificio.
Cada dataset queda con ~300 imagenes DJI a ~960x540, con los intrinsecos expresados en esa misma
resolucion, para entrenar con downscale_factor=1 en las dos tecnicas. El split (fraccion 0,9) lo
decide Nerfstudio a partir del orden de nombres, asi que es identico para ambas.

  paraguas  707 frames a 3840x2160 (COLMAP via ns-process-data) -> 305 frames equiespaciados,
            imagenes de images_4 (960x540), intrinsecos x0,25.
  templete  el subset de 308 frames a 954x535 ya usado por Nerfacto (RealityScan), sin cambios.
  panteon   el subset de 302 frames a 960x540 ya usado por Nerfacto (COLMAP), con los intrinsecos
            CORREGIDOS: el transforms.json original declaraba 3840x2160 sobre imagenes de 960x540.
            Se suma sparse_pc.ply del dataset completo (misma applied_transform) para inicializar Splatfacto.

Solo lee de las carpetas existentes; escribe en C:\\nerfstudio_work\\reentrenamiento-pareado\\datasets\\.
  python build_paired_datasets.py
"""
import json
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(r"C:\nerfstudio_work")
OUT = RAIZ / "reentrenamiento-pareado" / "datasets"
INTR = ("w", "h", "fl_x", "fl_y", "cx", "cy")


def escalar(d, f):
    for k in INTR:
        if k in d:
            d[k] = d[k] * f
    for k in ("w", "h"):
        if k in d:
            d[k] = int(round(d[k]))


def armar(nombre, transforms, carpeta_img, ply, factor=1.0, n_frames=None):
    dst = OUT / nombre
    (dst / "images").mkdir(parents=True, exist_ok=True)
    meta = json.loads(Path(transforms).read_text())
    frames = sorted(meta["frames"], key=lambda f: f["file_path"])
    if n_frames:
        frames = [frames[i] for i in np.linspace(0, len(frames) - 1, n_frames, dtype=int)]
    escalar(meta, factor)
    for fr in frames:
        escalar(fr, factor)
        nom = Path(fr["file_path"]).name
        if not (dst / "images" / nom).exists():
            shutil.copy2(Path(carpeta_img) / nom, dst / "images" / nom)
        fr["file_path"] = f"images/{nom}"
        fr.pop("mask_path", None)
    meta["frames"] = frames
    shutil.copy2(ply, dst / "sparse_pc.ply")
    meta["ply_file_path"] = "sparse_pc.ply"
    (dst / "transforms.json").write_text(json.dumps(meta, indent=2))
    # control: el tamano declarado tiene que ser el tamano real de las imagenes
    w, h = Image.open(dst / "images" / Path(frames[0]["file_path"]).name).size
    dw, dh = (meta.get("w") or frames[0]["w"]), (meta.get("h") or frames[0]["h"])
    assert (w, h) == (dw, dh), f"{nombre}: imagen {w}x{h} vs declarado {dw}x{dh}"
    n = len(frames)
    n_train = int(np.ceil(n * 0.9))
    info = {"dataset": nombre, "frames": n, "train": n_train, "eval": n - n_train, "resolucion": [w, h],
            "origen_transforms": str(transforms), "origen_imagenes": str(carpeta_img), "factor_intrinsecos": factor,
            "fl_x": meta.get("fl_x") or frames[0]["fl_x"]}
    (dst / "origen.json").write_text(json.dumps(info, indent=1, ensure_ascii=False), encoding="utf-8")
    print(info)


if __name__ == "__main__":
    par = RAIZ / "paraguas-vicentelopez" / "ns-data-drone"
    armar("paraguas", par / "transforms.json", par / "images_4", par / "sparse_pc.ply", factor=0.25, n_frames=305)
    tem = RAIZ / "thesis" / "02-templete-central" / "03-datasets" / "dji" / "dataset-nerfacto-308-subset"
    armar("templete", tem / "transforms.json", tem / "images", tem / "sparse_pc.ply")
    pan = RAIZ / "thesis" / "03-panteon-asociacion-catalana" / "03-datasets" / "dji"
    armar("panteon", pan / "dataset-nerfacto-302-subset" / "transforms.json", pan / "dataset-nerfacto-302-subset" / "images",
          pan / "dataset-splatfacto-1507-full" / "sparse_pc.ply", factor=0.25)
