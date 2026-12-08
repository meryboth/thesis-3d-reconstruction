# H4 — render sobre el registro híbrido DJI + Insta360

Generado por `04-notebooks/scripts/analyze_hybrid_render.py`. Splatfacto, 30 000 iteraciones, 960×540, media ± desvío de tres semillas (42, 43, 44). Las tres variantes de cada edificio comparten registro SfM y conjunto de evaluación (1 de cada 10 imágenes de cada dispositivo, fuera del entrenamiento).

## Templete Central

**PSNR (dB)**

| Entrenamiento | Todas las vistas (80) | Vistas DJI (49) | Vistas Insta360 (31) |
|---|---|---|---|
| Solo DJI | 20,03 ± 0,13 | 27,21 ± 0,21 | 8,68 ± 0,18 |
| Solo Insta360 | 11,85 ± 0,08 | 8,93 ± 0,05 | 16,45 ± 0,14 |
| Híbrido | 22,41 ± 0,12 | 26,34 ± 0,10 | 16,20 ± 0,19 |

**SSIM**

| Entrenamiento | Todas las vistas (80) | Vistas DJI (49) | Vistas Insta360 (31) |
|---|---|---|---|
| Solo DJI | 0,650 ± 0,004 | 0,870 ± 0,003 | 0,302 ± 0,009 |
| Solo Insta360 | 0,479 ± 0,004 | 0,416 ± 0,006 | 0,578 ± 0,000 |
| Híbrido | 0,743 ± 0,002 | 0,848 ± 0,002 | 0,577 ± 0,002 |

**LPIPS**

| Entrenamiento | Todas las vistas (80) | Vistas DJI (49) | Vistas Insta360 (31) |
|---|---|---|---|
| Solo DJI | 0,426 ± 0,004 | 0,167 ± 0,006 | 0,837 ± 0,003 |
| Solo Insta360 | 0,710 ± 0,004 | 0,814 ± 0,007 | 0,545 ± 0,002 |
| Híbrido | 0,346 ± 0,005 | 0,188 ± 0,005 | 0,595 ± 0,006 |

## Panteón Asociación Catalana

**PSNR (dB)**

| Entrenamiento | Todas las vistas (97) | Vistas DJI (61) | Vistas Insta360 (36) |
|---|---|---|---|
| Solo DJI | 18,56 ± 0,01 | 23,41 ± 0,01 | 10,34 ± 0,05 |
| Solo Insta360 | 11,63 ± 0,04 | 9,80 ± 0,06 | 14,73 ± 0,11 |
| Híbrido | 19,23 ± 0,08 | 21,99 ± 0,02 | 14,55 ± 0,18 |

**SSIM**

| Entrenamiento | Todas las vistas (97) | Vistas DJI (61) | Vistas Insta360 (36) |
|---|---|---|---|
| Solo DJI | 0,599 ± 0,000 | 0,793 ± 0,000 | 0,268 ± 0,001 |
| Solo Insta360 | 0,288 ± 0,002 | 0,208 ± 0,002 | 0,423 ± 0,003 |
| Híbrido | 0,619 ± 0,001 | 0,738 ± 0,000 | 0,418 ± 0,002 |

**LPIPS**

| Entrenamiento | Todas las vistas (97) | Vistas DJI (61) | Vistas Insta360 (36) |
|---|---|---|---|
| Solo DJI | 0,392 ± 0,001 | 0,186 ± 0,000 | 0,741 ± 0,001 |
| Solo Insta360 | 0,725 ± 0,003 | 0,782 ± 0,004 | 0,628 ± 0,003 |
| Híbrido | 0,421 ± 0,003 | 0,257 ± 0,001 | 0,700 ± 0,008 |

## Control

Diferencia máxima entre las métricas recalculadas sobre todas las vistas y las que informó `ns-eval`: PSNR 0,003 dB, SSIM 0,0006, LPIPS 0,0032.
