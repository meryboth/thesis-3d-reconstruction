# H5 — carga real de los splats en el visor web publicado

Medido el 08/12/2026 sobre https://thesis-3d-reconstruction.vercel.app, visor SuperSplat Viewer. Datos completos y método en `carga_visor_web.json`.

| Edificio | Archivo | Tamaño | Transferido | Tiempo hasta ver el modelo (mediana de 3) | Mínimo – máximo |
|---|---|---|---|---|---|
| Los Paraguas | `splat-editado.ply` | 52,2 MB | 45,7 MB | 2,8 s | 2,0 – 4,9 s |
| Templete Central | `splat-editado-v2.ply` | 74,5 MB | 64,2 MB | 4,1 s | 3,7 – 14,3 s |
| Panteón Asociación Catalana | `splat-editado.ply` | 74,4 MB | 67,4 MB | 6,1 s | 3,0 – 7,9 s |

Las nueve cargas terminaron sin error y con el modelo visible. Cada carga descarga el archivo de nuevo (sin caché del navegador). Entorno: Chromium 156 en Windows 11, GPU integrada AMD Radeon, ventana de 1280×720, red doméstica.

No se midió: velocidad de render durante la navegación, otros navegadores, dispositivos móviles ni conexiones lentas.

## Nube de puntos de SfM en el visor del archivo digital

Misma fecha y entorno. Una carga completa por edificio, sin caché. Datos en `carga_nube_sfm_web.json`.

| Edificio | Puntos | Tamaño | Transferido | Tiempo hasta ver la nube |
|---|---|---|---|---|
| Los Paraguas | 502 817 | 13,6 MB | 12,0 MB | 4,3 s |
| Templete Central | 771 468 | 51,4 MB | 24,5 MB | 7,0 s |
| Panteón Asociación Catalana | 683 233 | 44,7 MB | 21,7 MB | 5,2 s |

Las tres cargaron sin error. El tiempo incluye la carga de la aplicación del sitio.
