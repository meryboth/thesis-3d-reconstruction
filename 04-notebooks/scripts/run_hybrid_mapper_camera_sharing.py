"""H4 -- el dataset hibrido DJI + Insta360 con distintas asignaciones de camara (revision de diciembre 2026).

Las corridas hibridas de COLMAP nativo (run_hybrid_colmap_experiments.ps1) usaron
ImageReader.single_camera = 0: una camara (intrinsecos propios) por cada imagen. El rescate que
registro el 100 % uso en cambio UNA sola camara compartida por los dos dispositivos. Ninguna de
las dos es la configuracion fisicamente correcta, que es una camara por dispositivo.

Este script repite SOLO el mapper incremental, reutilizando las features y los matches ya
calculados (misma database.db: lo unico que cambia es que imagenes comparten intrinsecos):
  por-dispositivo  2 camaras: una para los fotogramas DJI y otra para los Insta360
  compartida       1 camara para todas las imagenes (control)
La condicion original (una camara por imagen) se lee de la corrida existente, sin recalcular.

No se toca la corrida original: la database.db se copia a la carpeta de trabajo y se edita la copia.
El modelo de camara (SIMPLE_RADIAL, focal inicial 1,2 x ancho, sin focal previa) queda igual.
El mapper corre en CPU (no usa GPU), con las opciones por defecto de COLMAP igual que la corrida original.

  python run_hybrid_mapper_camera_sharing.py correr [templete|panteon ...]
  python run_hybrid_mapper_camera_sharing.py resumen
Salida: C:\\nerfstudio_work\\h4-camaras\\<sitio>\\<condicion>\\ (modelos y logs) y
        00-auditoria/hybrid-camera-sharing/resultados.{json,md}
"""
import json
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(r"C:\nerfstudio_work")
TRABAJO = RAIZ / "h4-camaras"
OUT = Path(__file__).resolve().parents[2] / "00-auditoria" / "hybrid-camera-sharing"
IMAGEN = "ghcr.io/nerfstudio-project/nerfstudio:latest"
SITIOS = {
    "templete": {"nombre": "Templete Central", "dji_max": 487,
                 "corrida": RAIZ / "thesis/02-templete-central/01-experimentos/hybrid-dji-insta360-colmap/run-20260825-183608",
                 "imagenes": RAIZ / "panteon-chacarita/templete-central/dataset-clean"},
    "panteon": {"nombre": "Panteón Asoc. Catalana", "dji_max": 608,
                "corrida": RAIZ / "thesis/03-panteon-asociacion-catalana/01-experimentos/hybrid-dji-insta360-colmap/run-20260827-163722",
                "imagenes": RAIZ / "panteon-chacarita/panteon-asociacion-catalana/dataset-clean"},
}
CONDICIONES = ["por-dispositivo", "compartida"]


def n_frame(nombre):
    return int(re.search(r"(\d+)", nombre).group(1))


def anotar(t):
    TRABAJO.mkdir(parents=True, exist_ok=True)
    linea = f"{time.strftime('%Y-%m-%dT%H:%M:%S')}  {t}"
    print(linea, flush=True)
    with open(TRABAJO / "estado.log", "a", encoding="utf-8") as fh:
        fh.write(linea + "\n")


def preparar_db(sitio, cond, dst):
    s = SITIOS[sitio]
    db = dst / "database.db"
    shutil.copy2(s["corrida"] / "colmap" / "database.db", db)
    c = sqlite3.connect(db)
    imgs = c.execute("select image_id, name, camera_id from images").fetchall()
    dji = [i for i in imgs if n_frame(i[1]) <= s["dji_max"]]
    ins = [i for i in imgs if n_frame(i[1]) > s["dji_max"]]
    cam_dji, cam_ins = dji[0][2], (dji[0][2] if cond == "compartida" else ins[0][2])
    c.executemany("update images set camera_id=? where image_id=?",
                  [(cam_dji, i[0]) for i in dji] + [(cam_ins, i[0]) for i in ins])
    c.execute("delete from cameras where camera_id not in (?, ?)", (cam_dji, cam_ins))
    c.commit()
    info = {"imagenes": len(imgs), "dji": len(dji), "insta360": len(ins),
            "camaras": c.execute("select count(*) from cameras").fetchone()[0],
            "camaras_usadas": c.execute("select count(distinct camera_id) from images").fetchone()[0]}
    c.close()
    return info


def leer_images_bin(p):
    """Nombres de las imagenes registradas en un modelo COLMAP (images.bin)."""
    nombres = []
    with open(p, "rb") as fh:
        n = struct.unpack("<Q", fh.read(8))[0]
        for _ in range(n):
            fh.read(4 + 8 * 7 + 4)
            b = b""
            while (ch := fh.read(1)) != b"\x00":
                b += ch
            nombres.append(b.decode())
            fh.seek(struct.unpack("<Q", fh.read(8))[0] * 24, 1)
    return nombres


def componentes(sparse, dji_max):
    comp = []
    for d in sorted([x for x in Path(sparse).iterdir() if x.is_dir() and x.name.isdigit()], key=lambda x: int(x.name)):
        if not (d / "images.bin").exists():
            continue
        nom = leer_images_bin(d / "images.bin")
        nd = sum(n_frame(x) <= dji_max for x in nom)
        comp.append({"componente": d.name, "registradas": len(nom), "dji": nd, "insta360": len(nom) - nd})
    return sorted(comp, key=lambda x: -x["registradas"])


def correr(sitios):
    for cond in CONDICIONES:
        for sitio in sitios:
            s = SITIOS[sitio]
            dst = TRABAJO / sitio / cond
            if (dst / "listo.json").exists():
                anotar(f"SALTEA {sitio} {cond}")
                continue
            if dst.exists():
                shutil.rmtree(dst)
            (dst / "sparse").mkdir(parents=True)
            (dst / "snapshots").mkdir()
            anotar(f"PREPARA {sitio} {cond}")
            info = preparar_db(sitio, cond, dst)
            cmd = ["docker", "run", "--rm", "--cpus=3", "--memory=5g",
                   "-v", f"{s['imagenes']}:/dataset:ro", "-v", f"{dst}:/experiment", IMAGEN,
                   "colmap", "mapper", "--database_path", "/experiment/database.db", "--image_path", "/dataset",
                   "--output_path", "/experiment/sparse", "--Mapper.num_threads", "3",
                   "--Mapper.snapshot_path", "/experiment/snapshots", "--Mapper.snapshot_images_freq", "100"]
            (dst / "comando.txt").write_text(" ".join(cmd), encoding="utf-8")
            anotar(f"MAPPER {sitio} {cond} {info}")
            t0 = time.time()
            with open(dst / "mapper.log", "wb") as log:
                rc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
            minutos = round((time.time() - t0) / 60, 1)
            comp = componentes(dst / "sparse", s["dji_max"])
            (dst / "listo.json").write_text(json.dumps({"sitio": sitio, "condicion": cond, "rc": rc, "minutos": minutos,
                                                         **info, "componentes": comp}, indent=1), encoding="utf-8")
            anotar(f"{'OK    ' if rc == 0 else 'FALLO '} {sitio} {cond} rc={rc} {minutos} min, componentes: {comp[:3]}")
    anotar("FIN")
    resumen()


def resumen():
    filas = []
    for sitio, s in SITIOS.items():
        orig = componentes(s["corrida"] / "colmap" / "sparse", s["dji_max"])
        total = len(list(Path(s["imagenes"]).glob("*.jpg")))
        filas.append({"sitio": sitio, "condicion": "por-imagen (corrida original)", "imagenes": total, "componentes": orig})
        for cond in CONDICIONES:
            p = TRABAJO / sitio / cond / "listo.json"
            if p.exists():
                filas.append(json.loads(p.read_text(encoding="utf-8")))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "resultados.json").write_text(json.dumps(filas, indent=1, ensure_ascii=False), encoding="utf-8")
    md = ["# H4 — dataset híbrido DJI + Insta360 según la asignación de cámaras", "",
          "Generado por `04-notebooks/scripts/run_hybrid_mapper_camera_sharing.py`. Mismas features y mismos matches en las tres "
          "condiciones de cada edificio (misma `database.db`); cambia solo qué imágenes comparten intrínsecos. "
          "«Mayor componente» es el modelo con más imágenes registradas.", "",
          "| Edificio | Cámaras | Imágenes | Componentes | Mayor componente | % del dataset | DJI en el mayor | Insta360 en el mayor | Mapper (min) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        c = f["componentes"]
        m = c[0] if c else {"registradas": 0, "dji": 0, "insta360": 0}
        pct = f"{100 * m['registradas'] / f['imagenes']:.2f}".replace(".", ",")
        md.append(f"| {SITIOS[f['sitio']]['nombre']} | {f['condicion']} | {f['imagenes']} | {len(c)} | {m['registradas']} | {pct} | "
                  f"{m['dji']} | {m['insta360']} | {str(f.get('minutos', '—')).replace('.', ',')} |")
    (OUT / "resultados.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "correr":
        correr(sys.argv[2:] or list(SITIOS))
    else:
        resumen()
