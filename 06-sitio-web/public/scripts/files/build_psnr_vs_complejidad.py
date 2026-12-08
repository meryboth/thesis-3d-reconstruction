"""
Grafico: PSNR (dataset DJI) vs. nivel de complejidad geometrica, una serie por
tecnica (Nerfacto / Splatfacto). Usado en el Cap. 5 (B3, Grafico 5.7).

Lee los resultados del reentrenamiento pareado (analyze_paired_retraining.py):
en cada edificio las dos tecnicas usan las mismas imagenes, resolucion, poses e
imagenes de evaluacion, con tres corridas (semillas 42, 43 y 44). Se grafica el
promedio con barras de +-1 desvio y, en gris, el valor de cada corrida.
"""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = r"C:\nerfstudio_work\thesis\00-auditoria\reentrenamiento-pareado\resultados.json"
OUT = r"C:\nerfstudio_work\thesis\00-auditoria\charts\07_psnr_vs_complejidad.png"

# nivel de complejidad: 1=baja (Paraguas), 2=media (Templete), 3=alta (Panteon)
sitios = [("paraguas", "Los Paraguas\n(baja)"), ("templete", "Templete Central\n(media)"),
          ("panteon", "Panteón Asoc. Catalana\n(alta)")]
x = [1, 2, 3]
series = [("nerfacto", "Nerfacto (NeRF)", "#1f77b4", "o"),
          ("splatfacto", "Splatfacto (3DGS)", "#9467bd", "s")]

# etiquetas que se bajan un poco para no pisar la linea que llega al punto
BAJAR = {("splatfacto", 2), ("nerfacto", 3)}

datos = json.load(open(RES, encoding="utf-8"))["por_configuracion"]

fig, ax = plt.subplots(figsize=(9, 6))
for clave, etiqueta, color, marca in series:
    psnr = [datos[f"{s}/{clave}"]["psnr"] for s, _ in sitios]
    medias = [p["media"] for p in psnr]
    desvios = [p["desvio"] for p in psnr]
    ax.errorbar(x, medias, yerr=desvios, fmt=marca + "-", color=color, markersize=9,
                linewidth=2, capsize=6, capthick=1.5, label=etiqueta)
    for xi, p in zip(x, psnr):
        ax.scatter([xi + 0.06] * len(p["valores"]), p["valores"], s=14, color="0.35", zorder=3)
        derecha = xi == 1 or (clave, xi) == ("splatfacto", 2)  # etiqueta del lado donde no pasa la linea
        ax.annotate(f"{p['media']:.2f} ± {p['desvio']:.2f}".replace(".", ","), (xi, p["media"]),
                    textcoords="offset points", xytext=(26 if derecha else -14, -12 if (clave, xi) in BAJAR else 0),
                    ha="left" if derecha else "right", va="center", fontsize=9, color=color)

ax.scatter([], [], s=14, color="0.35", label="Cada corrida (3 por punto)")
ax.set_xticks(x)
ax.set_xticklabels([n for _, n in sitios])
ax.set_xlim(0.7, 3.3)
ax.set_ylim(15.5, 31.5)
ax.set_ylabel("PSNR (dB) — más alto es mejor")
ax.set_title("PSNR según el nivel de complejidad geométrica (dataset DJI)\n"
             "Promedio de tres corridas en igualdad de condiciones; barras: ±1 desvío")
ax.grid(True, alpha=0.3)
ax.legend()

fig.tight_layout()
fig.savefig(OUT, dpi=150)
print("guardado:", OUT)
