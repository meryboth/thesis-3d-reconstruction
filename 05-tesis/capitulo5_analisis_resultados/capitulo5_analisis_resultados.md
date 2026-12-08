**CAPÍTULO 5**

**Análisis de Resultados**

Este capítulo contiene los resultados de los experimentos de esta tesis y sus respectivos análisis, algunos validan las hipótesis planteadas al comienzo de esta investigación y otros la refutan. A continuación voy a enumerar los benchmarks que vamos a estar analizando con el fin de comparar estos resultados con lo esperado:

- B1 - Plantea una comparativa de las tres técnicas (fotogrametría, NeRF y 3DGS) con el fin de identificar ventajas y desventajas de cada uno de estos algoritmos

- B2 - Busca identificar el impacto del preprocesamiento del dataset utilizando dos técnicas distintas, por un lado una que solo elimina distractores y por otro lado otra más invasiva que elimina el contexto de los edificios

- B3 - Analiza el impacto de las técnicas de cara a la reconstrucción de distinta complejidad geométrica. 

- B4 - Analiza el impacto de utilizar múltiples dispositivos con el fin de generar un dataset diverso multi-cámara. 

- B5 - Valida la compatibilidad con formatos web de los outputs de cada uno de los resultados. 

Como está planteado en el Capítulo 1, el objetivo de estos experimentos tiene un fin en común: identificar el mejor pipeline para reconstruir tridimensionalmente edificios a partir de imágenes y colaborar en la integración de estos resultados con un flujo de reconstrucción HBIM y un potencial archivo digital compatible con web. 

**<u>5.1 Resumen de los benchmarks</u>**

Antes de profundizar en el detalle de los resultados de cada benchmark, la siguiente tabla (Tabla 5.1), resume la ejecución de cada una de estas pruebas y detalla el edificio en el cual se ejecutó y el dataset que se utilizó para las pruebas.

| Benchmark                          | Hipótesis | Estado                                                                                                                                                                                                                                                                           | Casos cubiertos                                             |
| ---------------------------------- | --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| B1 — Técnicas (caso de referencia) | H1        | Ejecutado (SfM, NeRF, 3DGS)                                                                                                                                                                                                                                                      | Templete Central, dataset DJI                               |
| B2 — Preprocesamiento              | H2        | Ejecutado (dataset curado y dataset con máscara, entrenados con ambas técnicas; una corrida por configuración)                                                                                                                                                                                               | Templete Central, dataset DJI                               |
| B3 — Complejidad geométrica        | H3        | Ejecutado (NeRF, 3DGS; SfM cualitativo)                                                                                                                                                                                                                                          | Los Paraguas, Templete Central, Panteón Asociación Catalana |
| B4 — Dataset multi-dispositivo     | H4        | Ejecutado (SfM + reconstrucción completa sobre Templete Central **y** Panteón Asociación Catalana; SfM híbrido repetido con tres asignaciones de cámara y render sobre el registro híbrido); cobertura reconstruida (%) no medida, por falta de referencia geométrica de control | Templete Central, Panteón Asociación Catalana               |
| B5 — Web y reproducibilidad        | H5        | Evaluación documental de formatos; carga medida de los splats en el visor publicado; reproducibilidad por terceros no evaluada                                                                                                                                                                                                                     | Los tres casos (evaluación de formatos)                     |

*Tabla 5.1 — Estado de ejecución de los cinco benchmarks al cierre de esta tesis.*

**<u>5.2 B1 — Técnicas sobre el caso de referencia: Templete Central (H1)</u>**

**5.2.1 Métricas cuantitativas**

El objetivo de este benchmark es identificar cómo performa cada una de las técnicas relevadas (SfM, NeRF y 3DGS) sobre un mismo caso de estudio: El templete central del Sexto Panteón de Chacarita. Para este relevamiento se utilizaron 308 imágenes del Templete capturadas con el drone DJI Neo 2, las mismas para Nerfacto y Splatfacto, y se realizaron tres corridas para tener resultados que sean representativos. La siguiente tabla (Tabla 5.2) expresa el análisis de los resultados utilizando las siguientes variables:

**PSNR (Peak Signal-to-Noise Ratio):** Crea una comparativa pixel a pixel entre el render del output y la imagen del dataset con el fin de medir en decibelios la coincidencia. Cuanto más alto sea el valor más fiel es la reconstrucción. 

**SSIM (Structural Similarity Index Measure)** ([Wang et al., 2004](#ref-wang-2004))**:** Esta técnica lo que hace es comparar parámetros como luminancia, contraste y estructura (patrones de bordes, texturas). Cuanto más cerca de 1 será el resultado mayor es la coincidencia. 

**LPIPS (Learned Perceptual Image Patch Similarity)** ([Zhang et al., 2018](#ref-zhang-2018))**:** Esta técnica de comparación usa una red neuronal ya entrenada que se parece mucho a como una persona interpretaría la imagen, puede por ejemplo identificar si una reconstrucción 'se ve mal'. Este índice es contrario a los anteriores y refleja mayor similitud en su cercanía con el valor de 0. 

**Tiempo de entrenamiento:** Esta variable es fundamental para entender los costos de correr cada procesamiento y empezar a dimensionar el impacto que puede tener en un posterior plan de generación de un archivo digital de obras locales. Aquellos procesamientos que duren menos tiempo serán ponderados con el fin de obtener un pipeline que sea reproducible. 

**Peso del output:** El peso de los archivos que se generan como resultado tiene como finalidad medir si es viable o no subir en una plataforma o en algún archivo digital los resultados. Aquellos archivos que pesen menos serán ponderados por sobre los más pesados. 

Antes de avanzar con el análisis del benchmark es importante entender que el output del proceso de SfM no es comparable en tres variables con NeRF y 3DGS, las tres primeras variables corren sobre videos renderizados como resultados de estos procesamientos, y la técnica de SfM no es renderizable ya que su output es una nube de puntos densa y una malla texturizada. Esto no afecta la validación del benchmark porque podemos comparar las técnicas también desde un enfoque cualitativo y no solo cuantitativo a partir de las métricas, por lo tanto compensamos el análisis de SfM evaluando directamente los resultados del procesamiento a nivel cualitativo. 

| Técnica                              | PSNR (dB)                                | SSIM          | LPIPS           | Tiempo de entrenamiento                           | Peso del output                                 |
| ------------------------------------ | ---------------------------------------- | ------------- | --------------- | ------------------------------------------------- | ----------------------------------------------- |
| SfM (RealityScan, malla texturizada) | *(sin PSNR/SSIM comparable — ver 5.2.3)* | —             | —               | *(etapa de SfM, no reportada como entrenamiento)* | 3 934,3 MB (.obj) + 62,4 MB (textura 8192×8192) |
| Nerfacto (NeRF)                      | 18,92 ± 0,12                             | 0,590 ± 0,005 | 0,330 ± < 0,001 | 114 ± 6 min                                       | 167,9 MB (checkpoint)                           |
| Splatfacto (3DGS)                    | 20,44 ± 0,11                             | 0,742 ± 0,003 | 0,297 ± 0,005   | 122 ± 3 min                                       | 74,7 MB (splat.ply, 315 787 gaussianas)         |

*Tabla 5.2 — B1, resultados cuantitativos sobre el caso de referencia (Templete Central, dataset DJI). Nerfacto y Splatfacto se entrenaron con las mismas 308 imágenes a 954×535, las mismas poses y 30 000 iteraciones, y se evaluaron sobre las mismas 30 imágenes, que no se usaron en el entrenamiento. Métricas y tiempos: promedio ± desvío de tres corridas (semillas 42, 43 y 44); los tiempos se midieron con el equipo compartido con otro proceso. El peso del splat y la cantidad de gaussianas corresponden al modelo exportado y publicado en el archivo web, entrenado con el dataset completo (1232 imágenes). Fuente: [`analyze_paired_retraining.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_paired_retraining.py#scripts), [`analyze_output_weights.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_output_weights.py#scripts), [`analyze_gaussian_splats.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_gaussian_splats.py#scripts).*

![Comparación Foto original / Nerfacto / Splatfacto — Templete Central, DJI, fotograma inicial](../../00-auditoria/fidelidad-geometrica/02-templete-central/dji/comparacion_00000.jpg)

*Figura 5.1 — Primer fotograma de la grilla comparativa (recorrido DJI del Templete Central), vista frontal desde el camino de acceso. Splatfacto reproduce con nitidez la cubierta, las columnas y la textura del solado de piedra; Nerfacto muestra un suavizado algo mayor en esas mismas zonas, sin perder la geometría general.*

![Comparación Foto / Nerfacto / Splatfacto — Templete Central, DJI, otro fotograma](../../00-auditoria/fidelidad-geometrica/02-templete-central/dji/comparacion_00292.jpg)

*Figura 5.2 — Segundo fotograma de la grilla, vista completa del edificio desde otro punto del camino de acceso. El patrón de la Figura 5.1 se sostiene: ambas técnicas reproducen fielmente la geometría, con Splatfacto algo más nítido en los bordes de mayor contraste.*

![Renders comparativos Foto / Nerfacto / Splatfacto — Templete Central, DJI](../../00-auditoria/fidelidad-geometrica/02-templete-central/dji/comparacion_00608.jpg)

*Figura 5.3 — Tercer fotograma de la grilla, plano más cercano sobre la losa y las columnas. Ambas técnicas reproducen correctamente la losa, las columnas y el detalle de las nervaduras de hormigón; el render de Splatfacto conserva bordes ligeramente más nítidos que el de Nerfacto.*

![Comparación Foto / Nerfacto / Splatfacto — Templete Central, DJI, vista elevada con ghosting en Splatfacto](../../00-auditoria/fidelidad-geometrica/02-templete-central/dji/comparacion_00924.jpg)

*Figura 5.4 — Cuarto fotograma de la grilla, vista elevada del edificio. Es la excepción del conjunto: Splatfacto presenta una franja de ghosting horizontal a la altura del horizonte, un artefacto localizado ausente en el render de Nerfacto sobre la misma vista.*

![Comparación Foto / Nerfacto / Splatfacto — Templete Central, DJI, quinto fotograma](../../00-auditoria/fidelidad-geometrica/02-templete-central/dji/comparacion_01228.jpg)

*Figura 5.5 — Quinto y último fotograma de la grilla, vista similar a la Figura 5.1 con peatones en el encuadre. Se sostiene el mismo patrón general: Splatfacto reproduce bordes y texturas con mayor nitidez, Nerfacto con un suavizado algo mayor en esas mismas zonas.*

Las Figuras 5.1 a 5.5 son los cinco fotogramas analizados por el script [`build_fidelity_comparisons.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_fidelity_comparisons.py#scripts).

La Tabla 5.2 ya adelanta la magnitud del export de Splatfacto (315 787 gaussianas). Esa cifra corresponde al modelo publicado en el archivo web, entrenado con el dataset completo de 1232 imágenes, y no a las corridas de 308 imágenes de la misma tabla. El Gráfico 5.1 caracteriza esa nube de gaussianas: casi dos tercios (64,6%) tiene opacidad estimada por encima de 0,5, y solo un 7,3% está por debajo de 0,05 (gaussianas casi transparentes, ya vemos un resultado candidato a limpieza en SuperSplat por la cantidad de gaussianas que conforman el contexto del edificio y no solo la reproducción del mismo).

![Distribución de opacidad de las gaussianas — Templete Central, DJI, Splatfacto](../../02-templete-central/02-resultados-finales/dji/splatfacto/export/gaussian-splat-opacity-histogram.png)

*Gráfico 5.1 — Distribución de opacidad estimada de las 315 787 gaussianas exportadas para el Templete Central (dataset DJI). Fuente: [`analyze_gaussian_splats.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_gaussian_splats.py#scripts).*

![Distribución espacial de las gaussianas — Templete Central, DJI, Splatfacto](../../02-templete-central/02-resultados-finales/dji/splatfacto/export/gaussian-splat-spatial-scatter.png)

*Gráfico 5.2 — Distribución espacial (proyecciones XY/XZ) de las gaussianas exportadas para el Templete Central. A diferencia de la nube de puntos densa de SfM (Gráfico 5.9), aquí no se distingue una silueta arquitectónica nítida: se observa un núcleo denso concentrado cerca del origen (la escena registrada) rodeado por un halo disperso de gaussianas de baja densidad que se extiende varias veces el tamaño del objeto — candidatas, junto con las de opacidad casi nula del Gráfico 5.1, a la limpieza de outliers en SuperSplat mencionada en el Capítulo 6 (sección 6.2.3).*

Los resultados dieron cuenta de la superioridad de la técnica de Gaussian Splatting por sobre NeRF: en PSNR la ventaja fue de +1,5 dB y en SSIM la ventaja fue de +0,152, en LPIPS Splatfacto también fue superior dando un resultado de 0,297 contra 0,330 (en LPIPS un valor más bajo es mejor). 

**5.2.2 Fidelidad geométrica — Nerfacto vs. Splatfacto vs. SfM**

A simple vista los resultados de NeRF y 3DGS son bastante similares y ambos logran representar con éxito la geometría y los aspectos esenciales de la materialidad. En al menos 4 de 5 fotogramas se pueden visualizar que ambas técnicas logran reproducir con éxito la interpretación de la losa en voladizo y las molduras de la misma, siendo un detalle de su materialidad que logra una correcta interpretación. Hay un caso interesante y es la presencia de una mancha en una captura de 3DGS (Figura 5.4). Lo que se puede ver en la imagen suele denominarse ghosting y es la presencia de zonas borradas o tapadas por otros gaussianos que se anteponen a la captura de la cámara en ese punto de vista (también llamado floaters por su naturaleza de estar suspendidos y no adosados directamente a la geometría principal). A pesar de este error puntual se puede concluir en que 3DGS es una técnica que rinde mejor por un pequeño margen en este edificio. Su capacidad de reconstrucción logra los resultados más nítidos al momento de representar materialidad. 

Como última instancia vamos a comparar los resultados de SfM, el video/gif a continuación contiene una animación del recorrido generado por el procesamiento, donde no solo puede visualizarse la nube de puntos sino también el camino establecido por las imágenes y sus posicionamientos. Como puede verse en la animación SfM logró una representación fiel del edificio y también puede visualizarse con detalle las reproducciones de su geometría y su materialidad. En general la captura es fiel a la obra y solo pueden identificarse defectos menores como la ausencia de puntos en algunas zonas de la cubierta, un defecto que puede estar relacionado con la presencia de sombras específicas al momento de la captura que pueden haber sido identificadas como vacíos.

![templete-central-sfm-2.gif](../../00-auditoria/relevamiento-videos/templete-central-sfm-2.gif)

*Figura 5.6 — Templete Central, reconstrucción SfM en RealityScan: vista a nivel del suelo de la nube de puntos junto a las posiciones de cámara recuperadas del recorrido con DJI, que rodean el edificio en anillos a distinta altura.*

**5.2.3 SfM — Malla texturizada y potencial de integración BIM**

La malla texturizada obtenida con RealityScan para el Templete Central tiene 17 688 149 vértices y 35 376 582 triángulos, con una textura única de 8192×8192 px (62,4 MB). Su geometría es consistente, a excepción de estos defectos mencionados en la sección anterior donde se identifican ausencias de continuidad en la cubierta. 

![](media/2026-09-01-13-31-22-image.png)

*Figura 5.7 — Templete Central, malla texturizada obtenida con RealityScan: vista cenital de la cubierta, donde se aprecian las discontinuidades —zonas sin geometría— sobre la losa superior.*

![](media/2026-09-01-13-33-17-image.png)

*Figura 5.8 — Templete Central, malla texturizada obtenida con RealityScan: vista desde el nivel del suelo, con las columnas, la losa nervurada y los carteles y rejas bajo la cubierta, junto a las posiciones de cámara del recorrido.*

Como mencionamos con anterioridad, el output de SfM no puede ser comparable con NeRF y 3DGS por lo tanto su evaluación en este benchmark está orientada a cualidades visuales que podamos identificar a simple vista. Podemos afirmar que la interpretación de SfM dio como resultado una geometría explícita, que su materialidad asignada se corresponde visualmente con lo capturado en el dataset, y quitando excepciones puntuales ya mencionadas la representación se ve completa y representa fielmente a la obra. Su resultado podría utilizarse tranquilamente como referencia para construir un modelado 3D preciso utilizando el mesh de RealityScan como parámetro de representación. 

Algo importante a considerar sobre el output de SfM, es que su nube de puntos y su malla 3D podrían utilizarse en flujos HBIM: en Autocad, Revit, Sketchup, y Blender, por mencionar algunos de los software más utilizados que permiten abrir este tipo de archivos con alta compatibilidad. Por otro lado, si evaluamos el output de NeRF y de 3DGS, si bien el segundo es bastante más liviano por su formato .ply lo cierto es que habría que encarar un proceso de conversión para hacer compatible estos archivos con un flujo de reconstrucción BIM. 

![templete-central-sfm.gif](../../00-auditoria/relevamiento-videos/templete-central-sfm.gif)

*Figura 5.9 — Templete Central, reconstrucción SfM en RealityScan: vista aérea de la nube de puntos y del anillo de posiciones de cámara que envuelve al edificio.*

**<u>5.3 B2 — Benchmark de preprocesamiento ComfyUI (H2)</u>**

**5.3.1 Comparación con dataset sin distractores**

La primera etapa de este benchmark tiene como finalidad medir el impacto de los distractores en el dataset, por lo tanto el primer flujo de procesamiento que se creo se hizo con la finalidad de eliminar la incidencia de personas, vehículos y aves. Para correr el workflow de procesamiento sobre el dataset original se creó un pipeline de ejecución local de ComfyUI con detección y segmentación por instancia (YOLOv8-seg, vía Ultralytics ([Jocher et al., 2023](#ref-jocher-2023)), filtrado a las clases COCO `person`/`bird`/car), y luego se corrió un procesamiento de inpainting (LaMa; [Suvorov et al., 2022](#ref-suvorov-2022)) para realizar una reconstrucción de los píxeles eliminados. El workflow completo se corrió de forma local por GPU sin ningún tipo de costo. 

![](media/2026-09-01-13-54-22-image.png)

*Figura 5.10 — Workflow de limpieza de distractores en ComfyUI: del dataset original de 1232 imágenes DJI a la detección y segmentación por instancia con YOLOv8-seg, el filtro de clases COCO person/bird/car, el inpainting con LaMa y el Dataset B curado.*

El procesamiento se hizo sobre el dataset completo de Templete Central que tenía 1232 imágenes, generando como resultado un Dataset B curado con 1232 imágenes alteradas por el workflow.  De las 1232 imágenes, **648 (52,6%) tenían al menos un distractor detectado y removido**; en las 584 restantes el pipeline no encontró nada que remover y la imagen quedó sin alterar. La cobertura promedio de máscara sobre las imágenes con detección fue bastante baja (0,22% del cuadro), consistente con el hecho de que los distractores son objetos puntuales (una persona, un grupo de aves) y no ocupan una porción grande dentro de los frames.

![Detección de distractores por imagen — dataset DJI completo](../../00-auditoria/preprocesamiento-comfyui/batch_deteccion_conteo.png)

*Gráfico 5.3 — Cantidad de imágenes con y sin distractor detectado, sobre las 1232 del dataset DJI completo. Fuente: [`build_comfyui_batch_stats_charts.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_comfyui_batch_stats_charts.py#scripts), a partir de `dataset-dji-comfyui-clean/logs/batch_log.csv`.*

![Distribución de cobertura de máscara entre las imágenes con detección](../../00-auditoria/preprocesamiento-comfyui/batch_cobertura_mascara_histograma.png)

*Gráfico 5.4 — Distribución de la cobertura de máscara (% del cuadro reconstruido) entre las 648 imágenes con al menos una detección. La mayoría concentra menos del 0,3% del cuadro; la cola larga hacia la derecha corresponde a los casos de múltiples distractores en un mismo fotograma (p. ej. la Figura 5.12).*

Esta primera parte aún no nos permite validar nuestra hipótesis: lo que se obtiene es un nuevo dataset para correr nuevamente los tres procesamientos de reconstrucción 3D, pero aún no tenemos información valiosa sobre el impacto que este procesamiento de ComfyUI tuvo en los resultados.

**5.3.2 Evidencia visual del impacto del preprocesamiento**

A continuación se detalla una comparación visual entre el dataset original y el obtenido a partir del primer procesamiento en ComfyUI. El objetivo de esta comparación es dar cuenta visualmente de aquellos distractores que se han eliminado de las imágenes. Las capturas muestran casos visuales representativos del dataset donde puede visualizarse la eliminación de distractores. 

![Comparación Foto original / Dataset limpio — aves en cielo](../../00-auditoria/preprocesamiento-comfyui/02-templete-central/comparacion_00607_aves-en-cielo.jpg)

*Figura 5.11 — Fotograma 00607: siete aves en vuelo detectadas y eliminadas del cielo. Caso favorable para el inpainting (fondo uniforme, sin textura que reconstruir): el resultado es indistinguible de una toma sin aves.*

![Comparación Foto original / Dataset limpio — tres personas removidas](../../00-auditoria/preprocesamiento-comfyui/02-templete-central/comparacion_00839_tres-personas.jpg)

*Figura 5.12 — Fotograma 00839: tres personas detectadas y eliminadas simultáneamente (una parcialmente en el borde inferior izquierdo, dos caminando sobre el solado). Confirma que el pipeline escala a múltiples distractores en un mismo cuadro, no solo a casos de un único objeto.*

![Comparación Foto original / Dataset limpio — persona sobre piso de piedra](../../00-auditoria/preprocesamiento-comfyui/02-templete-central/comparacion_00522_persona-piso-piedra.jpg)

*Figura 5.13 — Fotograma 00522: persona eliminada sobre el solado de piedra irregular. Caso desfavorable para el inpainting: la persona desaparece por completo (no queda hueco ni silueta), pero el área reconstruida es perceptiblemente más borrosa que el patrón de piedra circundante — la misma limitación de LaMa en texturas complejas ya documentada en la sección 5.2.2 para el inpainting de Splatfacto. Es el tipo de caso, junto con la Figura 5.12, más representativo del dataset real: la mayoría de las detecciones ocurren sobre el solado de piedra que rodea la construcción, no contra fondos uniformes como el cielo.*

**5.3.3 Pipeline de limpieza: nodos y decisiones de diseño**

A continuación realizamos un recorrido detallado sobre las decisiones de diseño de este pipeline y la responsabilidad de cada uno de los nodos que lo conforman. 

![Diagrama del pipeline de limpieza de distractores en ComfyUI](../../00-auditoria/preprocesamiento-comfyui/pipeline-comfyui-limpieza.png)

*Figura 5.14 — Pipeline de limpieza de distractores ejecutado en ComfyUI. Fuente: [`build_comfyui_pipeline_diagram.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_comfyui_pipeline_diagram.py#scripts).*

Si bien el workflow completo tiene la funcionalidad de identificar y enmascarar la presencia de distractores en cada uno de los frames del dataset, cada nodo o componente de este sistema tiene una responsabilidad distinta en la obtención de este objetivo en común. A continuación se realiza un repaso por las principales decisiones de diseño que se realizaron al momento de pensar este workflow:

- **Detección con segmentación de instancia, no solo cajas delimitadoras.** `UltralyticsDetectorProvider` con YOLOv8m-seg produce, además de la caja, una máscara con la silueta exacta de cada objeto detectado. Se eligió sobre un detector de cajas simple porque una caja rectangular alrededor de una persona parada cubriría también una franja considerable por fuera de su silueta. De este modo evitamos la sobre-generación de píxeles y optimizamos el área a reconstruir. 

- **Cambio en el umbral de detección.** Con el umbral por defecto de `ImpactSimpleDetectorSEGS`, una revisión visual mostró que aves pequeñas o lejanas contra el cielo no se detectaban. Con la decisión de bajar de umbral llegamos a mayor precisión en la identificación sin generar falsos positivos. 

- **Clases ya definidas por YOLOv8-seg.** El modelo utilizado ya contiene clases que matchean con algunos de los distractores que buscábamos identificar: personas, vehículos y aves. Restringiendo la limpieza exclusivamente a estas tres clases evitamos invadir otras formas geométricas que pudieran impactar en la arquitectura como columnas, cubiertas y otros elementos. 

- **Expansión de máscara (crecer 10 px, difuminar 6 px).** La decisión de elevar el borde de las máscaras y expandirlo de forma difumado lo que genera es un área de reconstrucción un poco más amplia y por ende evitamos que aparezcan bordes duros vinculados a los objetos identificados. Esto genera que el enmascaramiento pueda difuminarse con el fondo y no se note tanto en los frames.

- **LaMa como modelo de inpainting, no MAT ni SDXL+Fooocus.** Antes de elegir definitivamente a LaMa como modelo de inpainting se probaron otros modelos como MAT y SDXL+Fooocus. Con el primero se lograron resultados muy parecidos al de LaMa, el segundo generaba un resultado levemente superior a LaMa pero el costo de procesamiento era mayor y se estimaban horas y horas de incidencia para conseguir un resultado levemente superior. Teniendo en cuenta esta comparativa se optó por LaMa ya que los resultados fueron satisfactorios y el impacto en tiempos fue reducido. 

**5.3.4 Resultado de la reconstrucción sobre el Dataset B — contraste de H2**

El primer paso fue re-entrenar el proceso de COLMAP pero reutilizando las poses y las cámaras que ya estaban definidas en el archivo transform.json que se había utilizado para procesar el dataset original. Esto dio como resultado una nube de puntos que pudo utilizarse tanto para obtener insights de SfM como para correr los procesos de NeRF y 3DGS. 

Al igual que las corridas sobre el dataset original se utilizó NerfStudio como software para entrenar tanto Nerfacto como Splatfacto. A continuación pueden visualizarse los parámetros de salida de cada render obtenido como resultado:

| Técnica    | Dataset             | PSNR (dB) | SSIM  | LPIPS |
| ---------- | ------------------- | --------- | ----- | ----- |
| Nerfacto   | Sin procesar        | 19,13     | 0,594 | 0,359 |
| Nerfacto   | Dataset B (ComfyUI) | 17,84     | 0,545 | 0,389 |
| Splatfacto | Sin procesar        | 24,63     | 0,839 | 0,135 |
| Splatfacto | Dataset B (ComfyUI) | 22,28     | 0,754 | 0,227 |

*Tabla 5.3 — Templete Central (DJI): métricas de render del dataset sin procesar y del Dataset B curado con ComfyUI, por técnica. Las cuatro filas se midieron con `ns-eval` sobre imágenes de evaluación, que no se usaron en el entrenamiento. Nerfacto: 954×535, con 308 imágenes (sin procesar) y 307 (Dataset B), 30 de evaluación en cada caso. Splatfacto: 477×267, con 1232 y 1228 imágenes, 123 y 122 de evaluación. Una corrida por fila; los conjuntos de evaluación de las dos filas de cada técnica no son idénticos imagen por imagen. Las dos técnicas no son comparables entre sí, por la diferencia de imágenes y de resolución.*

![Comparación PSNR/SSIM/LPIPS, dataset sin procesar vs. Dataset B, por técnica](../../00-auditoria/h2-comfyui-comparison/h2_psnr_ssim_lpips_raw_vs_clean.png)

*Gráfico 5.5 — PSNR, SSIM y LPIPS del Templete Central (DJI), dataset sin procesar vs. Dataset B (ComfyUI), por técnica, con los datos de la Tabla 5.3. Fuente: [`build_h2_comparison_chart.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_h2_comparison_chart.py#scripts).*

**Lectura de los resultados — H2 no se sostiene sin matices:**

Podemos afirmar que la hipótesis que planteamos no se sostiene: el dataset preprocesado no mejora sus métricas en comparación con el dataset original. 

Primero vamos a analizar los resultados tomando como parámetro solo el entrenamiento de 3DGS: las tres métricas empeoran con el dataset procesado, tanto la fidelidad pixel a pixel (PSNR y SSIM) como la similitud perceptual (LPIPS). Este resultado puede estar vinculado al procesamiento de LaMa y la creación de píxeles nuevos que afectan la lectura y la interpretación del edificio: el procesamiento sumó puntos dentro de la interpretación que fueron difíciles de matchear entre imágenes porque fueron inventados por este modelo y no se encontraban realmente en el registro original. 

En NeRF el resultado va en el mismo sentido: todas las métricas comparativas empeoran con el dataset procesado con ComfyUI. 

Ninguna de las métricas acompaña la teoría de que la percepción del edificio es mejor con un preprocesamiento de los datos, por lo que no hay argumentos para sostener lo que planteamos en H2: el preprocesamiento que busca eliminar distractores empeora los resultados de NeRF y Gaussian Splatting.

**5.3.5 Máscara de entrenamiento (aislamiento de fondo)**

Como mencionábamos en secciones anteriores de esta investigación, la validación de esta hipótesis tiene dos partes: por un lado validar la incidencia de distractores en los resultados y por otra introducir un preprocesamiento más contundente en el dataset que nos permita aislar el edificio completamente de su contexto y medir cómo esto incide en el resultado de las técnicas de NeRF y Gaussian Splatting.

A continuación se utilizan algunos fotogramas testigos con la finalidad de mostrar como obtuvimos el dataset nuevo. Se generó un enmascaramiento de los edificios con ComfyUI, que luego se utilizó como filtro directamente en NerfStudio al momento de correr los entrenamientos: se utilizó como dataset el original pero cada imagen está acompañada de su máscara (un proceso que aísla al edificio de su contexto), la máscara le indica al entrenamiento qué ignorar y a qué hacer foco. En los resultados vemos que los edificios ocupan tan sólo un tercio de las imágenes y las métricas se midieron en relación al edificio aislado. 

![Foto original / máscara / resultado aislado — fotograma 00000](../../00-auditoria/preprocesamiento-mascara/comparacion_00000_mascara.jpg)

*Figura 5.15 — Fotograma 00000: foto original, máscara de entrenamiento RMBG-2.0 y resultado de aplicarla, de izquierda a derecha. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

![Foto original / máscara / resultado aislado — fotograma 00308](../../00-auditoria/preprocesamiento-mascara/comparacion_00308_mascara.jpg)

*Figura 5.16 — Fotograma 00308, mismo procedimiento. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

![Foto original / máscara / resultado aislado — fotograma 00462](../../00-auditoria/preprocesamiento-mascara/comparacion_00462_mascara.jpg)

*Figura 5.17 — Fotograma 00462, mismo procedimiento. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

![Foto original / máscara / resultado aislado — fotograma 00616](../../00-auditoria/preprocesamiento-mascara/comparacion_00616_mascara.jpg)

*Figura 5.18 — Fotograma 00616, mismo procedimiento. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

![Foto original / máscara / resultado aislado — fotograma 00924](../../00-auditoria/preprocesamiento-mascara/comparacion_00924_mascara.jpg)

*Figura 5.19 — Fotograma 00924, mismo procedimiento, con una persona en el encuadre. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

![Foto original / máscara / resultado aislado — fotograma 01078](../../00-auditoria/preprocesamiento-mascara/comparacion_01078_mascara.jpg)

*Figura 5.20 — Fotograma 01078, mismo procedimiento. Fuente: [`build_masking_before_after.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_before_after.py#scripts).*

**5.3.6 Resultado de entrenar con la máscara**

Como en el caso anterior no se realizó una corrida nueva de COLMAP sino que se aprovechó la referencia del archivo de transform.json para obtener las cámaras y sus posiciones y utilizar el masking para aislar los edificios al momento de correr tanto Nerfacto como Splatfacto dentro de NerfStudio. 

Se entrenaron ambas técnicas sobre el Templete Central (DJI) con esta máscara: Splatfacto sobre las 1232 imágenes completas y Nerfacto sobre el mismo subset de 308 imágenes ya usado en las demás comparaciones de Nerfacto. Cada técnica se comparó con y sin máscara y se realizó una corrida por configuración, siendo el fin de este experimento la comparación entre el procesamiento con las imágenes originales y el procesamiento con la máscara. 

| Técnica    | Entrenamiento | PSNR imagen completa (dB) | PSNR solo edificio (dB) | PSNR solo fondo (dB) | SSIM solo edificio | LPIPS solo edificio |
| ---------- | ------------- | ------------------------- | ----------------------- | -------------------- | ------------------ | ------------------- |
| Splatfacto | Sin máscara   | 24,63                     | 26,20                   | 24,22                | 0,867              | 0,047               |
| Splatfacto | Con máscara   | 13,34                     | 27,40                   | 11,34                | 0,874              | 0,039               |
| Nerfacto   | Sin máscara   | 19,13                     | 18,27                   | 19,95                | 0,523              | 0,171               |
| Nerfacto   | Con máscara   | 10,66                     | 17,02                   | 9,13                 | 0,487              | 0,183               |

*Tabla 5.4 — Templete Central (DJI): métricas de render sin máscara y con máscara de entrenamiento RMBG-2.0, por técnica y por región de la imagen. «Solo edificio» es la región que cubre la máscara (34,5 % de la imagen en promedio) y «solo fondo» el resto. Una corrida por configuración, 30 000 iteraciones. Splatfacto: 1232 imágenes a 478×268, 123 imágenes de evaluación; Nerfacto: 308 imágenes a 955×537, 30 imágenes de evaluación. Dentro de cada técnica, las dos corridas se miden sobre las mismas imágenes de evaluación; las dos técnicas no son comparables entre sí. Fuente: [`analyze_masked_region_metrics.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_masked_region_metrics.py#scripts).*

![PSNR sin máscara vs. con máscara de entrenamiento, por región de la imagen y por técnica](../../00-auditoria/masking-comparison/masking_psnr_ssim_lpips_raw_vs_masked.png)

*Gráfico 5.6 — PSNR del Templete Central (DJI) sin máscara y con máscara de entrenamiento, por técnica, medido sobre la imagen completa, solo sobre el edificio y solo sobre el fondo (cifras de la Tabla 5.4). Fuente: [`build_masking_comparison_chart.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_comparison_chart.py#scripts).*

Los resultados de estas pruebas indican que sobre la imagen completa las métricas caen pero porque al no haber entrenamiento sobre el fondo este es interpretado como ruido. Sobre el edificio en sí las métricas mejoran en Gaussian Splatting y en NeRF los resultados no terminan de ser concluyentes, es decir que las métricas son muy parecidas sin la realización del preprocesamiento. El ruido que se percibe en la tercera columna de Figura 5.21 es ruido que pertenece al fondo y no afecta la interpretación del edificio en sí sino que es una expresión de esta falta del contexto en el entrenamiento. 

El aprendizaje de esta prueba indica que la máscara no empeora la reconstrucción del edificio pero sí hay una pérdida en la interpretación del entorno. Cuando pensamos en la presencia de un archivo digital web y en la importancia de generar este archivo para documentar la existencia de los proyectos también entendemos el entorno de los mismos como un aspecto clave para entender la arquitectura, por lo tanto entendiendo que este preprocesamiento no mejora la interpretación del edificio podríamos concluir que este experimento sólo aporta pérdida del contexto de las obras, y por ende no es una práctica que podamos recomendar en pos de construir un pipeline definitivo. 

![Comparación visual: foto original, predicción raw y predicción con máscara — Splatfacto y Nerfacto](../../00-auditoria/masking-comparison/visual_comparison_masking.jpg)

*Figura 5.21 — Templete Central (DJI): foto original, predicción del modelo raw y predicción del modelo con máscara, sobre tres fotogramas de evaluación — bloque superior Splatfacto, bloque inferior Nerfacto. En ambas técnicas la predicción con máscara reproduce el edificio con fidelidad razonable, pero el fondo se renderiza como ruido en vez de quedar vacío o uniforme: motas de color en Splatfacto, una masa oscura/humosa en Nerfacto (degradación visual mayor). Fuente: [`build_masking_visual_comparison.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_masking_visual_comparison.py#scripts).*

| Técnica    | Dataset     | Tiempo de entrenamiento | Render (fps) | Rayos/seg |
| ---------- | ----------- | ----------------------- | ------------ | --------- |
| Nerfacto   | Sin máscara | 46 min 1 s              | 0,376        | 192 K     |
| Nerfacto   | Con máscara | 1 h 50 min 21 s         | 0,361        | 185 K     |
| Splatfacto | Sin máscara | 33 min 41 s             | 6,65         | 849 K     |
| Splatfacto | Con máscara | 1 h 3 min 55 s          | 6,94         | 887 K     |

*Tabla 5.5 — Tiempo de entrenamiento (30 000 iteraciones, medido por mtime de config.yml→checkpoint, igual criterio que la Tabla 5.2) y velocidad de render en evaluación (`ns-eval`), sin máscara vs. con máscara. Una corrida por celda; dentro de cada técnica, las dos corridas usan la misma resolución (Nerfacto 955×537, Splatfacto 478×268). Fuente: timestamps de archivo y `eval_results.json` de cada corrida.*

Otro dato importante a medir dentro de este experimento es el costo computacional y los tiempos de procesamiento, contraria a mi predicción, los tiempos no se optimizaron por reducir los píxeles o la región a procesar en las imágenes, más bien todo lo contrario. El entrenamiento es más lento en ambas técnicas: en Gaussian Splatting demora el doble, y en NeRF demora un poco más que el doble en una sola corrida. La explicación más probable del costo extra posiblemente esté vinculado al esfuerzo adicional que tiene que realizar NerfStudio para aplicar el enmascaramiento al momento de procesar las imágenes. 

La velocidad de render en evaluación (fps), en cambio, es prácticamente idéntica entre raw y con máscara en ambas técnicas — un dato esperable, ya que la máscara solo interviene en el entrenamiento, no en la inferencia.

Teniendo en cuenta que el objeto a reconstruir se encontraba aislado de su contexto, algo esperable era una reducción notable de gaussianas al momento de analizar el resultado del splat final, sin embargo la evaluación no valida esta expectativa:

|                                  | Raw                  | Con máscara          |
| -------------------------------- | -------------------- | -------------------- |
| Gaussianas exportadas            | 315.787              | 646.359              |
| Extensión bounding box (X, Y, Z) | 156,7 × 126,0 × 49,7 | 156,5 × 135,5 × 55,3 |
| Volumen bounding box             | 981.706              | 1.171.092            |
| Opacidad media (alpha)           | 0,659                | 0,359                |

*Tabla 5.6 — Templete Central (DJI), Splatfacto: nube de gaussianas exportada, raw vs. con máscara de entrenamiento. Fuente: [`analyze_masked_splat_comparison.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_masked_splat_comparison.py#scripts).*

El resultado indica que la máscara no reduce la cantidad de floaters ni el halo completo de gaussianas dispersas: el modelo exporta más del doble de gaussianas. Lo que sí cambia notablemente es la claridad y la distribución de las mismas: se reconocen más gaussianas transparentes concentradas, posiblemente para reemplazar aquellas regiones del contexto que el entrenamiento no llega a reconocer ni como fondo ni como suelo. 

Para dar cierre a este capítulo paso el limpio aquellas conclusiones de la investigación:

- La eliminación de distractores no mejora los resultados de NeRF y de 3DGS. 

- La eliminación de fondos y contexto general de las obras en Splatfacto mejora y Nerfacto no es concluyente. 

- El tiempo de procesamiento es del doble que el procesamiento original en Gaussian Splatting, y en NeRF superior por poco al doble. 

- El conteo de gaussianas es notablemente mayor en el caso del dataset alterado, a pesar de que muchas de estas gaussianas son transparentes. 

**<u>5.4 B3 — Escalabilidad ante complejidad geométrica (H3)</u>**

**5.4.1 Matriz de resultados**

Uno de los aspectos más importantes de esta investigación tiene como foco descubrir si hay variaciones de resultados en las tres técnicas si consideramos casos de estudio donde la complejidad arquitectónica sea en ascenso. Tomando en cuenta que Los Paraguas es la obra de menor complejidad geométrica, el Templete Central es una obra de complejidad media, y el Panteón de la Asociación Catalana es la obra de mayor complejidad arquitectónica por sus ornamentos y sus dos cúpulas. 

Para el siguiente análisis se utilizó un dataset por edificio y dentro de cada edificio las dos técnicas utilizan el mismo. El mismo dispositivo de captura es el drone DJI Neo 2. Y se compararon los resultados de cada uno de los procesamientos: SfM, NeRF y 3DGS. 

| Complejidad | Caso                        | Técnica    | PSNR (dB)    | SSIM            | LPIPS           | Δ PSNR (Splat − Nerf) |
| ----------- | --------------------------- | ---------- | ------------ | --------------- | --------------- | --------------------- |
| Baja        | Los Paraguas                | Nerfacto   | 25,85 ± 0,23 | 0,869 ± 0,015   | 0,140 ± 0,004   |                       |
| Baja        | Los Paraguas                | Splatfacto | 30,30 ± 0,07 | 0,936 ± < 0,001 | 0,107 ± 0,001   | +4,45                 |
| Media       | Templete Central            | Nerfacto   | 18,92 ± 0,12 | 0,590 ± 0,005   | 0,330 ± < 0,001 |                       |
| Media       | Templete Central            | Splatfacto | 20,44 ± 0,11 | 0,742 ± 0,003   | 0,297 ± 0,005   | +1,52                 |
| Alta        | Panteón Asociación Catalana | Nerfacto   | 17,11 ± 0,13 | 0,444 ± 0,007   | 0,374 ± 0,004   |                       |
| Alta        | Panteón Asociación Catalana | Splatfacto | 22,79 ± 0,03 | 0,802 ± < 0,001 | 0,179 ± < 0,001 | +5,68                 |

*Tabla 5.7 — B3, PSNR, SSIM y LPIPS por técnica y nivel de complejidad geométrica (dataset DJI). En cada edificio, Nerfacto y Splatfacto se entrenaron con las mismas imágenes (305 en Los Paraguas, 308 en el Templete Central y 302 en el Panteón), a 960×540 (954×535 en el Templete), con las mismas poses y 30 000 iteraciones, y se evaluaron sobre las mismas 30 imágenes, que no se usaron en el entrenamiento. Promedio ± desvío de tres corridas (semillas 42, 43 y 44). El SfM de partida es COLMAP en Los Paraguas y el Panteón, y RealityScan en el Templete. Fuente: [`analyze_paired_retraining.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_paired_retraining.py#scripts).*

**Nota sobre la corrida original de Nerfacto en el Panteón.** La primera corrida de Nerfacto sobre el Panteón se entrenó con un error de configuración: el archivo de cámaras del subset de 302 imágenes declaraba una resolución de 3840×2160, mientras que las imágenes medían 960×540. En el Templete ese mismo desajuste se había corregido antes de entrenar. Esa corrida dio 10,45 dB y un render con artefactos, que en una versión anterior de este capítulo se atribuyeron a la complejidad del edificio. Con la cámara corregida, las tres corridas de la Tabla 5.7 dan 17,11 ± 0,13 dB. La corrida original se conserva en el repositorio como registro.

![PSNR vs. nivel de complejidad geométrica, por técnica](../../00-auditoria/charts/07_psnr_vs_complejidad.png)

*Gráfico 5.7 — PSNR según el nivel de complejidad geométrica (dataset DJI), una serie por técnica, con los datos de la Tabla 5.7. Cada punto es el promedio de tres corridas y la barra marca ±1 desvío; los puntos grises son las corridas individuales.*

Podemos asumir, analizando los datos obtenidos, que el procesamiento en NeRF baja cuando la complejidad arquitectónica y geométrica es mayor: 25,9 → 18,9 → 17,1 dB. El mayor salto se da entre Los Paraguas y el Templete, mientras que entre el Templete y el Panteón la diferencia es menor. 

En la reconstrucción con Gaussian Splatting los números no bajaron en orden con la complejidad: 30,3 → 20,4 → 22,8 dB. El Panteón, el edificio más complejo, rindió mejor que el Templete. En el caso de Templete Central hay un descenso de calidad, que puede estar vinculado al registro original y a la calidad del dataset y no tanto al algoritmo de reconstrucción, esto es una observación no validada realmente sino una posibilidad. Tal vez un dataset más pobre o con una iluminación más compleja por claroscuros puede tener incidencias en los resultados afectando las métricas de ese edificio en concreto. 

**5.4.2 Lectura de la divergencia entre técnicas**

A continuación vamos a analizar en detalle la comparación entre los renders del dataset original y los generados por NeRF y 3DGS. El objetivo es descubrir aquellas divergencias que hay entre técnicas al momento de analizar los resultados. 

![Comparación Foto / Nerfacto / Splatfacto — Los Paraguas, DJI](../../00-auditoria/fidelidad-geometrica/01-paraguas-vicentelopez/dji/comparacion_frame_00177.jpg)

*Figura 5.22 — Los Paraguas (complejidad baja), dataset DJI. Ambas técnicas son visualmente indistinguibles de la fotografía original a esta resolución — la referencia contra la que se mide la caída de calidad en los otros dos casos.*

- **Nerfacto sigue el patrón esperado por H3:** El análisis preliminar que anticipaba la hipótesis 3 es correcto para NeRF y se cumple al analizar el resultado de las tres obras. A medida que crece el detalle ornamental de la arquitectura el valor de PSNR disminuye notablemente y la comparación píxel a píxel se hace imprecisa.

- **Splatfacto y la calidad del SfM, una relación a investigar:** Esta hipótesis no termina de validarse porque no se confirma para el caso de Gaussian Splatting. Hay una posibilidad de establecer una ruta de investigación específica en la cual podamos verificar el nivel de cercanía entre la calidad de reconstrucción de SfM y su impacto en Gaussian Splatting y en NeRF pero con la información obtenida para esta tesis las pruebas no son concluyentes de que esto sea cierto. 

![Comparación Foto / Nerfacto / Splatfacto — Panteón Asociación Catalana](../../00-auditoria/fidelidad-geometrica/03-panteon-asociacion-catalana/dji/comparacion_pareado.jpg)

*Figura 5.23 — Comparación Foto / Nerfacto / Splatfacto sobre el Panteón Asociación Catalana (dataset DJI), con los modelos de la Tabla 5.7 (302 imágenes a 960×540, mismas poses, semilla 42) sobre la misma imagen de evaluación, la de PSNR mediano de Nerfacto. Las dos técnicas reconstruyen el remate y el frontis; el render de Nerfacto (centro) es más borroso, sobre todo en la vegetación, y el de Splatfacto (derecha) conserva más detalle. Fuente: [`build_paired_comparison_figure.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_paired_comparison_figure.py#scripts).*

La diferencia entre técnicas está vinculada tanto a la H1 como a la H3 combinadas: la calidad en el resultado no depende solamente de la complejidad geométrica sino que está fuertemente vinculada a la técnica de reconstrucción utilizada. Con el mismo dataset y el mismo registro de entrada de SfM, 3DGS supera a NeRF en los tres edificios, y la mayor diferencia se da en el Panteón, el caso de complejidad ornamental más alta (Figura 5.23). 

**5.4.3 Fidelidad geométrica por caso — SfM**

A continuación vamos a analizar de forma específica los resultados obtenidos en el procesamiento de fotogrametría y cómo estos han impactado en la reconstrucción de los tres edificios. 

En el caso de Los Paraguas podemos identificar que, si bien la geometría es simple y está bien constituida, hay zonas de la malla generada que presentan ausencias o huecos, un error que se repitió también al momento de reconstruir la cubierta del Templete Central. Estas ausencias de continuidad en la reconstrucción pueden estar vinculadas a registros oscuros del dataset que posiblemente fueron generados por sombras o efectos de la luz al momento del registro. La reconstrucción en 3D del Panteón es una de las más fieles de las tres, pese a la complejidad arquitectónica y ornamental de la obra. Tanto la nube densa de puntos como su reconstrucción en malla permiten identificar con precisión la obra y también reproducir en detalle algunos aspectos interesantes de su fachada: como los ornamentos de la cubierta, el detalle del vidrio partido en la puerta (una forma también de constatar deterioro como propone al comienzo esta tesis), y detalles muy precisos del estado de sus paredes y sus accesos. 

![Vista lateral de la malla SfM — Los Paraguas](../../00-auditoria/fidelidad-geometrica/01-paraguas-vicentelopez/sfm-cobertura/vista_lateral.webp)

*Figura 5.24 — Vista lateral de la malla SfM (RealityScan) de Los Paraguas, a nivel de piso. Columnas y cubierta se reconstruyen con nitidez y sin huecos visibles desde este ángulo; se aprecia la doble curvatura de la losa mencionada en el Capítulo 3 (sección 3.2.2), con el río de fondo.*

![Vista lateral de la malla SfM — Templete Central](../../00-auditoria/fidelidad-geometrica/02-templete-central/sfm-cobertura/vista_lateral_01.webp)

*Figura 5.25 — Vista lateral de la malla SfM (RealityScan) del Templete Central, a nivel de piso. Buen detalle de las nervaduras/molduras de la cara inferior de la losa y del ritmo de columnas; los objetos bajo la cubierta (carteles, elementos reflectantes) no quedan registrados con textura limpia.*

![Vista lateral de la malla SfM — Templete Central, ángulo cercano](../../00-auditoria/fidelidad-geometrica/02-templete-central/sfm-cobertura/vista_lateral_02.webp)

*Figura 5.26 — Segunda vista lateral del Templete Central, más cercana, con el piso empedrado en primer plano. Confirma la lectura de la Figura 5.25: buen detalle estructural de la losa y las columnas, con pérdida de calidad en los objetos y carteles bajo la cubierta.*

![](media/2026-09-01-16-22-50-image.png)

*Figura 5.27 — Panteón Asociación Catalana, nube de puntos densa en RealityScan: vista general del edificio con las posiciones de cámara del recorrido y la arboleda circundante reconstruida de forma dispersa.*

![](media/2026-09-01-16-25-50-image.png)

*Figura 5.28 — Panteón Asociación Catalana, nube de puntos densa en RealityScan: plano cercano sobre el frente, con los frontones ornamentados, la inscripción de la institución y las puertas de acceso.*

El análisis de las nubes densas de cada uno de los edificios nos permite entender con mayor precisión la calidad de reconstrucción de esta técnica. La identificación de ascenso en la cantidad de puntos de cada modelo habla del ascenso en la complejidad geométrica, y otro dato importante es el creciente outlier que asciende de un edificio a otro, lo cual indica también cierta degradación entre una geometría de complejidad baja a una de complejidad alta. La distancia media a vecino más cercano indica la dispersión de puntos, y también vemos que esta es mayor cuando la complejidad geométrica sube. 

| Caso                        | Fuente                     | Puntos     | Distancia media a vecino más cercano | % de puntos outlier (muestra) |
| --------------------------- | -------------------------- | ---------- | ------------------------------------ | ----------------------------- |
| Los Paraguas                | COLMAP (fusión densa)      | 502 817    | 8,8 mm                               | 3,1%                          |
| Templete Central            | RealityScan (export denso) | 17 688 149 | 38,3 mm                              | 7,2%                          |
| Panteón Asociación Catalana | RealityScan (export denso) | 17 871 606 | 57,8 mm                              | 8,0%                          |

*Tabla 5.8 — Densidad y calidad local de la nube de puntos densa por caso de estudio. Fuente: [`analyze_dense_clouds.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_dense_clouds.py#scripts).*

![Nube de puntos densa — Los Paraguas, proyecciones XY/XZ](../../01-paraguas-vicentelopez/02-resultados-finales/colmap-fotogrametria-densa/fused_medium_high_clean-scatter.png)

*Gráfico 5.8 — Los Paraguas: proyecciones XY (planta) y XZ (perfil) de la nube densa, nivelada respecto al plano del piso (a diferencia de Templete Central y Panteón Asociación Catalana, este caso proviene de COLMAP nativo en vez de RealityScan y no trae los ejes alineados de fábrica). La silueta de ambas cubiertas tipo "hongo" es reconocible en la proyección de perfil, incluyendo el vástago central de cada una; la proyección de planta muestra el contorno romboidal de ambas cubiertas vistas desde arriba.*

![Nube de puntos densa — Templete Central, proyecciones XY/XZ](../../02-templete-central/02-resultados-finales/dji/colmap-fotogrametria/nube-densa-scatter.png)

*Gráfico 5.9 — Templete Central: proyecciones XY/XZ de la nube densa (RealityScan, dataset DJI). La proyección de planta muestra el anillo de la trayectoria de vuelo del dron rodeando la losa cuadrada; el perfil XZ reconstruye con nitidez la cubierta plana elevada sobre la fila de columnas, coherente con las Figuras 5.3 y 5.25.*

![Nube de puntos densa — Panteón Asociación Catalana, proyecciones XY/XZ](../../03-panteon-asociacion-catalana/02-resultados-finales/dji/colmap-fotogrametria/nube-densa-scatter.png)

*Gráfico 5.10 — Panteón Asociación Catalana: proyecciones XY/XZ de la nube densa (RealityScan, dataset DJI). El perfil XZ reconstruye con claridad la silueta de las dos cúpulas del panteón: la cuadrada del cuerpo principal y la del acceso secundario entre la arboleda circundante mencionada en el Capítulo 3 (sección 3.4.2) como fuente de distracciones para el registro.*

**<u>5.5 B4 — Dataset multi-dispositivo (H4)</u>**

**5.5.1 Registro SfM: solo drone vs. solo cámara vs. híbrido**

Otra de las hipótesis que buscamos validar en esta investigación está vinculada con la posibilidad de obtener datasets enriquecidos por capturas de distintos dispositivos. Para conseguir muestras que nos permitan validar este experimento se utilizaron registros de dos cámaras: DJI Neo 2, y la cámara Insta360, y se realizaron pruebas que permitieran comparar un dataset híbrido, de dos datasets obtenidos con ambas cámaras por separado. Los resultados se analizaron en una comparativa de dos edificios, por un lado el Templete Central y por otro el Panteón. A continuación analizamos los resultados: el híbrido del Templete se armó con 794 imágenes (487 del dron y 307 de la Insta360), mientras que el Panteón contó con 973 imágenes (608 del drone y 365 de la Insta360). Cada corrida de registro declaró las cámaras de forma distinta (una cámara por imagen, una por dispositivo o una sola compartida), y esa diferencia resultó determinante para el resultado, como se detalla en las secciones siguientes. 

| Caso                        | Dataset                                                                                                  | Imágenes | Cámaras declaradas           | % registrado (reportado por el wrapper)            | Imágenes en el mayor componente (verificado)                      |
| --------------------------- | -------------------------------------------------------------------------------------------------------- | -------- | ---------------------------- | -------------------------------------------------- | ----------------------------------------------------------------- |
| Templete Central            | Solo DJI (final)                                                                                         | 1234     | 1232 (export de RealityScan) | 99,84%                                             | 99,84%                                                            |
| Templete Central            | Solo Insta360 (final)                                                                                    | 307      | —                            | 99,67%                                             | 99,67%                                                            |
| Templete Central            | Híbrido, una cámara compartida (COLMAP vía `ns-process-data`, matching exhaustivo; componente rescatado) | 794      | 1                            | 0,38%                                              | **100,00%**                                                       |
| Templete Central            | Híbrido, una cámara por imagen (COLMAP nativo, matching exhaustivo)                                      | 794      | 794                          | 0,63%                                              | 0,63% (5 de 794, todas DJI)                                       |
| Templete Central            | Híbrido, una cámara por dispositivo (mismas correspondencias que la fila anterior)                       | 794      | 2                            | —                                                  | **99,75%** (792 de 794: 487 DJI + 305 Insta360)                   |
| Templete Central            | Híbrido, una cámara compartida (mismas correspondencias)                                                 | 794      | 1                            | —                                                  | **100,00%** (794: 487 DJI + 307 Insta360)                         |
| Panteón Asociación Catalana | Solo DJI (final)                                                                                         | 1507     | 1                            | 99,93%                                             | 99,93%                                                            |
| Panteón Asociación Catalana | Solo Insta360                                                                                            | 365      | —                            | 85,21%                                             | 85,21%                                                            |
| Panteón Asociación Catalana | Híbrido, una cámara por imagen (COLMAP nativo, matching exhaustivo)                                      | 973      | 973                          | — (corrida directa, sin wrapper `ns-process-data`) | **93,5%** (910 de 973: 608 DJI + 302 Insta360; ver sección 5.5.6) |
| Panteón Asociación Catalana | Híbrido, una cámara por dispositivo (mismas correspondencias que la fila anterior)                       | 973      | 2                            | —                                                  | 88,7% (863 de 973: 608 DJI + 255 Insta360)                        |
| Panteón Asociación Catalana | Híbrido, una cámara compartida (mismas correspondencias)                                                 | 973      | 1                            | —                                                  | **99,9%** (972 de 973: 608 DJI + 364 Insta360)                    |

*Tabla 5.9 — Registro SfM por composición de dataset y por asignación de cámaras. «Cámaras declaradas» es la cantidad de juegos de parámetros de lente que se le indican al SfM: uno por imagen, uno por dispositivo o uno compartido por todas las imágenes («—»: dato no registrado). «Mayor componente» es el modelo con más imágenes registradas. Una corrida por fila. Las filas «mismas correspondencias» reutilizan los puntos característicos y las correspondencias de la corrida con una cámara por imagen del mismo edificio y repiten solo la última etapa del SfM, con el mismo modelo de lente; la fila del componente rescatado es una corrida anterior, con otro modelo de lente. Las imágenes DJI de los datasets híbridos provienen de vuelos distintos a los de «Solo DJI». Fuente: [`analyze_sfm_registration_comparison.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_sfm_registration_comparison.py#scripts), [`parse_colmap_images_bin.py`](https://thesis-3d-reconstruction.vercel.app/?script=parse_colmap_images_bin.py#scripts), [`run_hybrid_mapper_camera_sharing.py`](https://thesis-3d-reconstruction.vercel.app/?script=run_hybrid_mapper_camera_sharing.py#scripts).*

**5.5.2 Hallazgo metodológico: componentes de reconstrucción desconectados**

El resultado más recurrente al momento de generar el procesamiento de SfM de los datasets híbridos fue la generación de varios componentes desconectados. El resultado que generó un 0,38% en el registro no solo generó componentes separados sino que el reporte que genera la herramienta falló al momento de generar el log. 

El siguiente diagrama muestra como RealityScan en un intento por reconstruir el camino de las cámaras y generar la nube de puntos genera dos componentes distintos que buscan recrear el mismo edificio, por un lado uno a una escala y por otro lado otro que repite la geometría general de la obra pero con una escala superior. Estos resultados fueron registrados en RealityScan utilizando el dataset híbrido de Insta360 + DJI Neo 2 en la reconstrucción del Panteón. 

![](media/2026-09-01-17-19-01-image.png)

*Figura 5.29 — Panteón Asociación Catalana, dataset híbrido DJI + Insta360 en RealityScan: los dos componentes de reconstrucción que el software genera para el mismo edificio, superpuestos y a escalas distintas.*

Algo muy parecido sucedió con el Templete Central, donde RealityScan reconstruyó dos componentes separados, por un lado una nube de puntos de 306 cámaras identificadas (de un total de 1281, este dataset en particular fue otro híbrido y no fue contemplado con la comparación en concreto que busca validar la hipótesis), y por otro lado un segundo componente de 728 cámaras (de un total de 1281 frames). Los intentos de alinear ambos componentes fallaron: RealityScan cuenta con una funcionalidad que permite seleccionar hasta seis puntos de referencia coincidentes entre ambos modelos con el fin de alinearlos en una segunda corrida. Estos intentos fallaron en ambos edificios generando nuevamente resultados de componentes dispersos y no una reconstrucción total. 

![](media/2026-09-01-17-22-11-image.png)

*Figura 5.30 — Templete Central, dataset híbrido de 1281 imágenes en RealityScan: primero de los dos componentes reconstruidos, con la mayor parte de los puntos sobre el terreno y apenas un fragmento del edificio resuelto.*

![](media/2026-09-01-17-23-52-image.png)

*Figura 5.31 — Templete Central, dataset híbrido de 1281 imágenes en RealityScan: segundo componente reconstruido, con la losa y las columnas del templete resueltas y el recorrido de cámaras cerrado alrededor del edificio.*

Pero RealityScan no fue la única herramienta en intentar correr un proceso de COLMAP y fallar en el intento: en un intento por correr el proceso de reconstrucción utilizando COLMAP desde Nerfstudio el software corriendo en Docker registró una sola cámara de 794 imágenes. Analizando el output y el resultado binario de COLMAP se llegó a la conclusión de que se habían generado dos componentes desconectados en su reconstrucción y eso había generado la falla. Si bien el primer componente tenía solo un 0,38%, el segundo logró un 100% en el posicionamiento de las 794 imágenes que encontró, y este segundo componente se utilizó como referencia de análisis para la evaluación de los resultados de Nerfacto y Splatfacto dentro de Nerfstudio en la sección 5.5.5.

Con el fin de identificar el patrón de error al momento de generar la reconstrucción de SfM se corrieron al menos tres pruebas más con datasets exploratorios, estos son de únicos dispositivos y no tienen impacto en la conclusión de esta hipótesis pero las pruebas se hicieron con el fin de comprender el alcance de reconstrucción y los patrones de configuración al momento de probar distintos dispositivos: por un lado un procesamiento secuencial con un subset de DJI, otro de Insta360 corriendo fisheye secuencial como parámetro de reconstrucción, y un tercero utilizando el subset de Insta360 pero en esta oportunidad seteando perspective secuencial como parámetro. Los tres generaron resultados pobres logrando posicionar menos del 5% de los frames. 

Tan solo este antecedente ya marcó un precedente en la investigación que nos llevó a comprender que la reconstrucción de SfM puede fallar si las variables de configuración no son seteadas de forma correcta desde el inicio: aquí el mayor aprendizaje está vinculado con la forma en que se declaran las cámaras cuando el dataset es híbrido: en los dos edificios, el registro más completo se obtuvo declarando una sola cámara compartida por todas las imágenes, y no una cámara por imagen. La complejidad en la reconstrucción puede estar vinculada al origen y las características de los lentes de cada una de estas cámaras, las diferencias en las características de los frames (la resolucion, el peso, la calidad, etc), y la complejidad de utilizar SfM cuando el tipo de procesamiento no es secuencial (siendo el registro secuencial el caso más feliz y simple al momento de procesar). 

La implicancia metodológica excede el caso puntual de esta tesis: **la tasa de registro reportada automáticamente por un wrapper de conversión SfM→Nerfstudio no debe aceptarse sin verificación cuando el dataset de entrada es heterogéneo** (múltiples dispositivos, múltiples orientaciones de lente, capturas no estrictamente secuenciales) — condiciones que, precisamente, son las que introduce H4 al combinar drone y cámara de acción. La sección 5.5.3 profundiza en el mecanismo geométrico detrás de esa dificultad, a partir de otra corrida sobre el mismo dataset en la que cambió la asignación de cámaras: una cámara por imagen, en lugar de una sola cámara compartida por todas las imágenes.

**5.5.3 Calidad de la correspondencia entre dispositivos:**

Con el fin de seguir obteniendo comparativas entre distintos datasets, se procedió a realizar una segunda corrida de COLMAP nativo sobre el dataset híbrido del Templete (un dataset con 794 imágenes). A diferencia de la anterior, que declaraba una sola cámara compartida por todas las imágenes, esta corrida declaró una cámara por imagen: se obtuvo el posicionamiento de tan solo 5 cámaras (un 0,63% del total). 

Para verificar si esa diferencia de configuración explicaba el resultado, se repitió únicamente la última etapa del SfM sobre las mismas correspondencias, cambiando solo la asignación de cámaras. Con una cámara por dispositivo se registraron 792 de las 794 imágenes, y con una cámara compartida, las 794 (Tabla 5.9). El mismo experimento se repitió en el Panteón, con 910, 863 y 972 imágenes registradas de 973, respectivamente.

La siguiente Tabla contiene la comparación del dataset del matching del COLMAP con el fin de interpretar qué tan bien se entendieron las imágenes entre sí durante el procesamiento. Los inliers promedio permiten entender qué matching geométrico hubo entre imágenes. Para aquellas imágenes que se encontraron correspondencia entre sí, no validaron otros aspectos de correspondencia entre geometrías de forma estricta. Y ahí en este indicador es donde vemos el índice más bajo, los datasets provenientes de la misma cámara encontraron mayor correspondencia entre pares. 

Inliers máximo nos permite validar el mejor caso, y los resultados son contundentes: el mejor par cruzado (183 inliers) es peor que el promedio de un par DJI-DJI (689) o incluso el promedio de un par Insta360-Insta360 (189). 

A modo de síntesis podemos confirmar que el matching entre imágenes no es un problema, sino más bien la correspondencia de geometrías una vez que el matching sucedió. Cuando se encuentra esta correspondencia entre cámaras distintas, el lazo entre pares es más débil. Es un factor que dificulta el registro, pero no alcanza para explicar la falla: con estas mismas correspondencias, el dataset se registró completo al declarar una cámara compartida.  

| Tipo de par       | Pares con algún match | Inliers promedio (pares con match) | Inliers máximo |
| ----------------- | --------------------- | ---------------------------------- | -------------- |
| DJI–DJI           | 48,9%                 | 689,1                              | 8.515          |
| Insta360–Insta360 | 45,7%                 | 189,0                              | 6.994          |
| **DJI–Insta360**  | 40,1%                 | **43,2**                           | **183**        |

*Tabla 5.10 — Calidad de matching por tipo de par de dispositivos, dataset híbrido de Templete Central. Fuente: [`analyze_hybrid_cross_camera_matching.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_hybrid_cross_camera_matching.py#scripts), sobre `database.db` de la corrida de matching exhaustivo con una cámara por imagen (794 cámaras declaradas).*

![Calidad de matching por tipo de par](../../00-auditoria/hybrid-cross-camera-matching/hybrid-cross-camera-matching-chart.png)

*Gráfico 5.11 — Inliers geométricamente verificados (promedio y máximo), por tipo de par de dispositivos.*

**5.5.4 Evidencia complementaria: calidad de render por dispositivo**

En el Capítulo 4 se definió una métrica cuantitativa de cobertura reconstruida en porcentaje, pero dicha métrica no pudo conseguirse por la ausencia una nube de puntos que permita correr una comparativa del tipo TLS. Es por eso que para reemplazar esta evidencia, y con el fin de seguir validando la viabilidad de operar con un dataset híbrido pese a las conclusiones de SfM, se realizó un análisis en base al renderizado de Nerfacto y Splatfacto por dispositivo. 

El diseño original de B4 (Capítulo 4, sección 4.5) acota la comparación entre dispositivos a la etapa de SfM. Sin embargo, para el Templete Central y el Panteón Asociación Catalana también se entrenaron Nerfacto y Splatfacto por separado sobre el dataset Insta360 (con fines de documentación del caso, no como parte del diseño formal de B4), lo que permite una comparación DJI vs. Insta360 a nivel de calidad de render — evidencia complementaria a H4 que no estaba contemplada en el alcance original del benchmark, pero que es la única comparación de dispositivo pertinente para esta hipótesis (a diferencia de B1/B3, que fijan el dispositivo en DJI por diseño, sección 5.4.1).

![PSNR y SSIM por sitio, dispositivo y técnica](../../00-auditoria/charts/05_psnr_ssim_por_sitio.png)

*Gráfico 5.12 — PSNR (barras) y SSIM (línea) por sitio, dispositivo y técnica, las diez combinaciones medidas. Corresponden a las corridas originales, una por barra, medidas sobre 100 imágenes de entrenamiento de cada una, y no a los experimentos de las Tablas 5.7, 5.11 y 5.13. La barra de Nerfacto con DJI en el Panteón es la corrida con la cámara mal declarada (sección 5.4.1); con la cámara corregida esa combinación da 17,11 dB (Tabla 5.7). Fuente: [`build_comparison_charts.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_comparison_charts.py#scripts).*

![LPIPS por sitio, dispositivo y técnica](../../00-auditoria/charts/06_lpips_por_sitio.png)

*Gráfico 5.13 — LPIPS (distancia perceptual, más bajo es mejor) por sitio, dispositivo y técnica. Mismas corridas y misma forma de medir que el Gráfico 5.12. Fuente: [`build_comparison_charts.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_comparison_charts.py#scripts).*

Podemos deducir por el análisis de los Gráficos 5.12 y 5.13 que el registro con DJI obtuvo mejores métricas que el de Insta360 en las combinaciones de edificio y técnica evaluadas, una vez descontada la corrida de Nerfacto con la cámara mal declarada (sección 5.4.1). Estas cifras corresponden a las corridas originales y se midieron sobre imágenes de entrenamiento, por lo que la comparación es orientativa. Lo que sí es consistente a modo de conclusión es que la utilización de un único dispositivo simplifica el proceso dentro del pipeline: ahorra tiempo de captura y de procesamiento, y evita tener que resolver la configuración de cámaras en el registro. 

![Comparación Foto / Nerfacto / Splatfacto — Templete Central, Insta360](../../00-auditoria/fidelidad-geometrica/02-templete-central/insta360/comparacion_frame_00155.jpg)

*Figura 5.32 — Templete Central, dataset Insta360. Nerfacto (centro) introduce un patrón de distorsión radial concéntrica en los bordes de la vista sintetizada, ausente tanto en la fotografía original (izquierda) como en Splatfacto (derecha).*

Otra conclusión interesante de la comparativa de frames de renders indica que NeRF es más sensible a la óptica de la cámara que otros tipos de procesamiento. Como vemos en la Figura 5.32 el render de NeRF muestra que se generaron circunferencias radicales que marcan la lente gran angular del dispositivo marcando el efecto de ojo de pez del lente. 3DGS no tiene registro de las características del lente, a pesar de haber generado una reconstrucción fiel del dataset en los resultados. 

**5.5.5 Resultado de reconstrucción sobre el dataset híbrido — contraste directo de H4**

Para contrastar H4 a nivel de render se partió del registro del dataset híbrido del Templete con una cámara compartida, que posicionó las 794 imágenes. Sobre ese mismo registro se entrenó Splatfacto de tres formas: solo con las imágenes del DJI, solo con las de la Insta360 y con las dos juntas (híbrido), con tres corridas de cada una. Los tres entrenamientos se evaluaron sobre las mismas imágenes apartadas, 1 de cada 10 de cada dispositivo, y las métricas se calcularon por separado para las vistas de cada uno (Tabla 5.11 y Gráfico 5.14).

Los resultados muestran que un modelo entrenado con un único dispositivo no logra reproducir las vistas del otro: el entrenado solo con DJI obtiene 27,21 dB en sus propias vistas y 8,68 dB en las de la Insta360, y el entrenado solo con Insta360, 16,45 dB y 8,93 dB respectivamente. El modelo híbrido rinde casi igual que el especializado en cada grupo de vistas: 26,34 dB en las vistas del DJI y 16,20 dB en las de la Insta360. Frente al modelo especializado pierde 0,87 dB en las vistas del DJI y 0,25 dB en las de la Insta360. Es decir, combinar dispositivos no mejora la calidad de las vistas del dron, pero permite que un solo modelo cubra los dos recorridos con una pérdida acotada frente al especializado. En las vistas de la Insta360 la calidad es baja en los tres entrenamientos, también en el que usa solo ese dispositivo.

| Entrenamiento | Imágenes de entrenamiento | PSNR (dB), vistas DJI | PSNR (dB), vistas Insta360 | SSIM, vistas DJI | SSIM, vistas Insta360 | LPIPS, vistas DJI | LPIPS, vistas Insta360 |
| ------------- | ------------------------- | --------------------- | -------------------------- | ---------------- | --------------------- | ----------------- | ---------------------- |
| Solo DJI      | 438                       | 27,21 ± 0,21          | 8,68 ± 0,18                | 0,870            | 0,302                 | 0,167             | 0,837                  |
| Solo Insta360 | 276                       | 8,93 ± 0,05           | 16,45 ± 0,14               | 0,416            | 0,578                 | 0,814             | 0,545                  |
| Híbrido       | 714                       | 26,34 ± 0,10          | 16,20 ± 0,19               | 0,848            | 0,577                 | 0,188             | 0,595                  |

*Tabla 5.11 — Templete Central: métricas de render de Splatfacto entrenado solo con las imágenes del DJI, solo con las de la Insta360 y con las dos (híbrido), medidas por separado sobre las vistas de evaluación de cada dispositivo. Los tres entrenamientos usan el mismo registro SfM (híbrido, una cámara compartida, 794 imágenes registradas), la misma resolución (960×540), 30 000 iteraciones y el mismo conjunto de evaluación: 80 imágenes fuera del entrenamiento (49 del DJI y 31 de la Insta360, 1 de cada 10 de cada dispositivo). PSNR: media ± desvío de tres corridas (semillas 42, 43 y 44); SSIM y LPIPS: media de las tres corridas. No incluye Nerfacto. Fuente: [`analyze_hybrid_render.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_hybrid_render.py#scripts).*

![PSNR de Splatfacto por imágenes de entrenamiento y por vistas de evaluación — Templete Central](../../00-auditoria/hybrid-render/hybrid_render_psnr_templete.png)

*Gráfico 5.14 — PSNR de Splatfacto sobre el Templete Central, entrenado solo con DJI, solo con Insta360 y con el híbrido, medido sobre las vistas de evaluación del DJI, las de la Insta360 y todas juntas (entre paréntesis, la cantidad de imágenes). Barras: media de tres corridas; bigotes: desvío. Fuente: [`build_hybrid_render_chart.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_hybrid_render_chart.py#scripts).*

**5.5.6 Segundo caso de estudio híbrido: reconstrucción completa del Panteón Asociación Catalana**

Con el fin de definir el impacto del dataset híbrido sobre el caso de mayor complejidad arquitectónica, se suma un análisis más para terminar de definir si la hipótesis H4 es válida. La primera parte de esta investigación fue la generación de un proceso de COLMAP sobre el dataset híbrido de DJI y Insta360 (Compuesto por 973 imágenes). El proceso corrió en una instancia de Docker y se utilizó NerfStudio, y se trató de una ejecución de 83 horas, la más extensa de todas las que conforman esta tesis. El componente principal registró 910 de las 973 imágenes (93,5%, verificado sobre `images.bin`); el resto quedó repartido en ocho componentes desconectados de 21 a 41 imágenes cada uno; en este caso el modelo principal integró los dos dispositivos. 

Para que la comparación sea lo más completa posible también se corrieron procesamientos de 3DGS y NeRF utilizando Nerfstudio, y las métricas que dieron como resultado son muy parecidas a lo ocurrido con Templete Central: hay matching entre pares pero el vínculo entre estos pares se vuelve muy débil cuando el algoritmo empieza a encontrar inconsistencias entre las cámaras. 

| Tipo de par       | Pares con algún match | Inliers promedio (pares con match) | Inliers máximo |
| ----------------- | --------------------- | ---------------------------------- | -------------- |
| DJI–DJI           | 31,6%                 | 647,3                              | 7.748          |
| Insta360–Insta360 | 25,1%                 | 170,0                              | 5.342          |
| **DJI–Insta360**  | 17,6%                 | **49,9**                           | **811**        |

*Tabla 5.12 — Calidad de matching por tipo de par de dispositivos, dataset híbrido del Panteón Asociación Catalana. Fuente: [`analyze_hybrid_cross_camera_matching_panteon.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_hybrid_cross_camera_matching_panteon.py#scripts), sobre `database.db` de la corrida `run-20260827-163722`, con una cámara por imagen (973 cámaras declaradas).*

![Calidad de matching por tipo de par, Panteón Asociación Catalana](../../00-auditoria/hybrid-cross-camera-matching/hybrid-cross-camera-matching-chart-panteon.png)

*Gráfico 5.15 — Inliers geométricamente verificados (promedio y máximo), por tipo de par de dispositivos, Panteón Asociación Catalana.*

| Entrenamiento | Imágenes de entrenamiento | PSNR (dB), vistas DJI | PSNR (dB), vistas Insta360 | SSIM, vistas DJI | SSIM, vistas Insta360 | LPIPS, vistas DJI | LPIPS, vistas Insta360 |
| ------------- | ------------------------- | --------------------- | -------------------------- | ---------------- | --------------------- | ----------------- | ---------------------- |
| Solo DJI      | 547                       | 23,41 ± 0,01          | 10,34 ± 0,05               | 0,793            | 0,268                 | 0,186             | 0,741                  |
| Solo Insta360 | 328                       | 9,80 ± 0,06           | 14,73 ± 0,11               | 0,208            | 0,423                 | 0,782             | 0,628                  |
| Híbrido       | 875                       | 21,99 ± 0,02          | 14,55 ± 0,18               | 0,738            | 0,418                 | 0,257             | 0,700                  |

*Tabla 5.13 — Panteón Asociación Catalana: métricas de render de Splatfacto entrenado solo con las imágenes del DJI, solo con las de la Insta360 y con las dos (híbrido), medidas por separado sobre las vistas de evaluación de cada dispositivo. Los tres entrenamientos usan el mismo registro SfM (híbrido, una cámara compartida, 972 de 973 imágenes registradas), la misma resolución (960×540), 30 000 iteraciones y el mismo conjunto de evaluación: 97 imágenes fuera del entrenamiento (61 del DJI y 36 de la Insta360, 1 de cada 10 de cada dispositivo). PSNR: media ± desvío de tres corridas (semillas 42, 43 y 44); SSIM y LPIPS: media de las tres corridas. No incluye Nerfacto. Fuente: [`analyze_hybrid_render.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_hybrid_render.py#scripts).*

![PSNR de Splatfacto por imágenes de entrenamiento y por vistas de evaluación — Panteón Asociación Catalana](../../00-auditoria/hybrid-render/hybrid_render_psnr_panteon.png)

*Gráfico 5.16 — PSNR de Splatfacto sobre el Panteón Asociación Catalana, entrenado solo con DJI, solo con Insta360 y con el híbrido, medido sobre las vistas de evaluación del DJI, las de la Insta360 y todas juntas (entre paréntesis, la cantidad de imágenes). Barras: media de tres corridas; bigotes: desvío. Fuente: [`build_hybrid_render_chart.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_hybrid_render_chart.py#scripts).*

Sobre el registro del Panteón con una cámara compartida (972 de 973 imágenes) se repitió el mismo experimento de render que en el Templete Central (Tabla 5.13, Gráfico 5.16 y Figura 5.33). El patrón es el mismo. Los modelos de un único dispositivo no reproducen las vistas del otro: el entrenado solo con DJI obtiene 23,41 dB en sus propias vistas y 10,34 dB en las de la Insta360, y el entrenado solo con Insta360, 14,73 dB y 9,80 dB respectivamente. El modelo híbrido rinde casi igual que el especializado en cada grupo de vistas, con 21,99 dB en las vistas del DJI y 14,55 dB en las de la Insta360. La pérdida frente al modelo especializado es algo mayor que en el Templete en las vistas del DJI (1,42 dB) y similar en las de la Insta360 (0,18 dB). Como en el Templete, la calidad en las vistas de la Insta360 es baja en los tres entrenamientos.

![Fotografía real y renders de Splatfacto entrenado solo con DJI, solo con Insta360 y con el híbrido — Panteón Asociación Catalana](../../00-auditoria/hybrid-render/hybrid_render_comparacion_panteon.jpg)

*Figura 5.33 — Panteón Asociación Catalana: una vista de evaluación del DJI (arriba) y una de la Insta360 (abajo), como fotografía real y como render de Splatfacto entrenado solo con DJI, solo con Insta360 y con el híbrido (semilla 42), con el PSNR de cada render. Cada vista es la de PSNR mediano del modelo híbrido entre las de su dispositivo. En la vista del DJI, el modelo entrenado solo con DJI y el híbrido reproducen la escena y el entrenado solo con Insta360 no; en la vista de la Insta360, ninguno de los tres renders alcanza la nitidez de la fotografía. Fuente: [`build_hybrid_render_figure.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_hybrid_render_figure.py#scripts).*

La prueba con el Panteón repite lo observado en el Templete Central. En los dos edificios el dataset híbrido se integró en un único modelo cuando las imágenes comparten cámara, y el modelo entrenado con el híbrido rindió casi igual que el especializado en las vistas de cada dispositivo, aunque en las de la Insta360 la calidad fue baja en todos los entrenamientos. La diferencia es una pérdida de entre 0,9 y 1,4 dB en las vistas del DJI y de unos 0,2 dB en las de la Insta360, frente al modelo entrenado con un solo dispositivo. El híbrido no mejoró la calidad de las vistas del dron en ninguno de los dos casos, y la cobertura reconstruida del edificio no pudo medirse.

A modo de conclusión podemos reflexionar que la captura secuencial generada con un mismo dispositivo genera resultados confiables que cumplen las expectativas, siempre que el dataset contenga recorridos lo suficientemente completos la reproducción va a ser fiel al registro generado y va a entregar reconstrucciones completas. 

**<u>5.6 B5 — Compatibilidad web y reproducibilidad (H5)</u>**

Otro aspecto a evaluar dentro de esta tesis está vinculado a la posible compatibilidad de estos resultados con su reproductibilidad en web. El objetivo de esta investigación es validar si es posible construir un archivo digital donde los usuarios puedan visualizar las reconstrucciones en 3D y descargarlas. Para hacer esto posible es importante entender el peso de los outputs y también su posible compatibilidad con web en base a sus formatos. La Tabla 5.14 reproduce el checklist de compatibilidad documental de formatos elaborado en el Capítulo 4 (sección 4.5, B5).

| Técnica           | Formato de output                | Visor(es) compatibles              | Conversión adicional requerida                                                         |
| ----------------- | -------------------------------- | ---------------------------------- | -------------------------------------------------------------------------------------- |
| SfM               | .obj/.mtl/textura → .glTF        | Three.js, Sketchfab, Potree        | Sí — conversión .obj → .glTF no es un paso nativo del pipeline actual                  |
| NeRF (Nerfacto)   | checkpoint .ckpt (pesos del MLP) | Ninguno de forma nativa            | Sí — requiere derivar video o nube de puntos; sin formato de distribución web estándar |
| 3DGS (Splatfacto) | .splat/.ply vía SuperSplat       | Visor web de SuperSplat, Sketchfab | No — export directo                                                                    |

*Tabla 5.14 — Checklist de compatibilidad web por técnica (evaluación documental). Fuente: Capítulo 4, sección 4.5 (B5).*

Además de la evaluación documental, se midió la carga real de los modelos de Gaussian Splatting en el archivo digital publicado. Los splats de los tres edificios se cargaron en el visor web sin conversión y sin errores, en tiempos de entre 2 y 14 segundos según el edificio y la carga. La medición se hizo en un solo equipo y con una sola conexión: no se probaron otros navegadores, dispositivos móviles ni la fluidez de la navegación.

| Caso | Modelo | Archivo cargado | Tamaño | Transferido | Tiempo hasta ver el modelo | Mínimo – máximo |
| --- | --- | --- | --- | --- | --- | --- |
| Los Paraguas | Gaussian Splatting | splat-editado.ply | 52,2 MB | 45,7 MB | 2,8 s | 2,0 – 4,9 s |
| Templete Central | Gaussian Splatting | splat-editado-v2.ply | 74,5 MB | 64,2 MB | 4,1 s | 3,7 – 14,3 s |
| Panteón Asociación Catalana | Gaussian Splatting | splat-editado.ply | 74,4 MB | 67,4 MB | 6,1 s | 3,0 – 7,9 s |
| Los Paraguas | Nube de puntos de SfM (502 817 puntos) | nube-densa.ply | 13,6 MB | 12,0 MB | 4,3 s | — |
| Templete Central | Nube de puntos de SfM (771 468 puntos) | nube-densa.ply | 51,4 MB | 24,5 MB | 7,0 s | — |
| Panteón Asociación Catalana | Nube de puntos de SfM (683 233 puntos) | nube-densa.ply | 44,7 MB | 21,7 MB | 5,2 s | — |

*Tabla 5.15 — Carga de los modelos en el archivo digital publicado, medida el 8 de diciembre de 2026. «Tiempo hasta ver el modelo»: desde que se pide la página del visor hasta que el modelo aparece en pantalla. Gaussian Splatting (visor SuperSplat Viewer): mediana, mínimo y máximo de tres cargas consecutivas por edificio, en cada una de las cuales el archivo se descargó de nuevo, sin la caché del navegador. Nube de puntos de SfM (visor propio del archivo digital): una carga por edificio, sin caché; el tiempo incluye la carga de la aplicación del sitio. En Los Paraguas se publica la nube densa completa; en el Templete Central y el Panteón, una versión reducida (la nube completa tiene unos 17,7 millones de puntos, Tabla 5.8). «Transferido»: bytes descargados con la compresión del servidor. Todas las cargas terminaron sin error. Entorno: Chromium 156 en Windows 11, GPU integrada, ventana de 1280×720, red doméstica. No se midieron la fluidez de la navegación, otros navegadores, dispositivos móviles ni conexiones lentas. Datos: `00-auditoria/web-load/`.*

El hallazgo más claro en relación a los archivos de importación es que NeRF es la técnica menos sólida para compatibilidad web, principalmente porque su output directo es un video renderizado que reproduce el recorrido original, o en su derecho nuevos recorridos seteados desde un viewer como el de NeRFStudio. 3DGS tiene una exportación compatible de forma directa con navegadores. La malla de SfM necesita antes una conversión de .obj a .glTF, que no forma parte del pipeline (Tabla 5.14). Algunas de las plataformas/librerías que posibilitan el renderizado web con Play Canvas que permite exportar archivos .splat y generar embebings que pueden renderizarse en cualquier aplicación web, o ThreeJS que funciona como un puente entre aplicaciones basadas en React y la visualización de archivos en 3D como mesh texturizados. 

**<u>5.7 Tasa de fallos, por sitio</u>**

Con el fin de garantizar la reproducibilidad del pipeline que va a proponer como flujo de trabajo recomendado para garantizar la reconstrucción es importante considerar la existencia de posibles fallas y poder contextualizarlas. La Tabla 5.16 resume los eventos de fallo detectados en los logs de procesamiento y entrenamiento (no incluye la etapa de SfM, cubierta en la sección 5.5).

| Caso                        | Fallos catastróficos | Inestabilidad de convergencia | Detalle                                                                                                                                                                            |
| --------------------------- | -------------------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Los Paraguas                | 2                    | 0                             | OOM de sistema y SIGKILL durante la fusión densa de COLMAP (`colmap stereo_fusion`)                                                                                                |
| Templete Central            | 3                    | 0                             | Archivo de entrada faltante (`transforms.json`); excepción de configuración (`not_use_single_camera_mode` solo funciona con `hloc`); archivo faltante en dataset ds8 de Splatfacto |
| Panteón Asociación Catalana | 0                    | 1 (3 reintentos)              | Reintentos del entrenamiento de Nerfacto (`04_nerfstudio_nerf_train`, 3 corridas)                                                                                                  |

*Tabla 5.16 — Tasa de fallos por sitio. Fuente: [`analyze_failure_rate.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_failure_rate.py#scripts).*

![Fallos por sitio](../../00-auditoria/charts/04_fallos_por_sitio.png)

*Gráfico 5.17 — Fallos catastróficos e inestabilidad de convergencia detectados en logs, por sitio.*

El Templete Central concentra la mayor cantidad de fallos catastróficos (3), en línea con ser el caso donde se probaron más variantes de dataset y configuración (subset secuencial, matching exhaustivo híbrido, múltiples estrategias de Insta360) — es decir, buena parte de estos fallos se podrían atribuir a la etapa exploratoria del proyecto donde buscábamos determinar qué tipo de dispositivo capturaba con mayor calidad y qué cantidad de imágenes garantizaba un resultado fiel, entre otras cosas. 

Teniendo en cuenta los aspectos mencionados es esperable un índice de fallas bajo si el usuario que intenta reproducir el pipeline respeta los siguientes consejos:

- La utilización de un único dispositivo al momento de realizar la captura, que simplifica el registro.

- Un recorrido uniforme helicoidal que garantice que cada aspecto del edificio es registrado en 360 en al menos dos o más alturas. 

**<u>5.8 Peso del archivo de output, por técnica</u>**

| Caso                        | Técnica    | Formato        | Peso                 |
| --------------------------- | ---------- | -------------- | -------------------- |
| Los Paraguas                | SfM        | .obj + textura | 755,9 MB + 47,1 MB   |
| Los Paraguas                | Nerfacto   | .ckpt          | 168,1 MB             |
| Los Paraguas                | Splatfacto | splat.ply      | 52,3 MB              |
| Templete Central            | SfM        | .obj + textura | 3 934,3 MB + 62,4 MB |
| Templete Central            | Nerfacto   | .ckpt          | 167,9 MB             |
| Templete Central            | Splatfacto | splat.ply      | 74,7 MB              |
| Panteón Asociación Catalana | SfM        | .obj + textura | 3 993,9 MB + 83,6 MB |
| Panteón Asociación Catalana | Nerfacto   | .ckpt          | 167,9 MB             |
| Panteón Asociación Catalana | Splatfacto | splat.ply      | 74,6 MB              |

*Tabla 5.17 — Peso del archivo de output final por caso y técnica (dataset DJI, el mismo criterio de B1/B3 — sección 5.4.1). El peso no es una métrica definida para H4 (Capítulo 4, sección 4.3.5); los valores de los outputs Insta360, del mismo orden de magnitud, están documentados en `00-auditoria/output-weights/` sin reproducirse aquí. Fuente: [`analyze_output_weights.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_output_weights.py#scripts).*

![Peso de archivo por técnica](../../00-auditoria/charts/02_peso_archivo_por_tecnica.png)

*Gráfico 5.18 — Peso del archivo de output por técnica, comparado entre casos.*

Un aspecto interesante de este análisis es el gran peso que tienen los archivos de SfM, algo que genera desafíos al momento de definir la mejor técnica ya que encima se trata del algoritmo de reconstrucción que mayor compatibilidad tiene con un flujo de trabajo en BIM. El mesh con textura es el output que más facilitaría una integración con BIM y una posibilidad de reconstrucción en modelado 3D como Blender o Revit, sin embargo es el tipo de output más incompatible con distribución por web considerando su peso. Esto nos da una primera pista de algo importante: es probable que el pipeline de archivo digital no sea el mismo que utilicemos para integraciones HBIM. Teniendo en cuenta las bondades de 3DGS y el bajo peso de sus outputs y su compatibilidad con web es probable que esta técnica sea la más recomendada para un archivo digital, mientras la nube de puntos densa de SfM se posiciona como el resultado más amigable para integrarse con softwares de BIM. 

**<u>5.9 Tiempo de procesamiento</u>**

| Caso                        | Nerfacto     | Splatfacto  |
| --------------------------- | ------------ | ----------- |
| Los Paraguas                | 106 ± 17 min | 78 ± 7 min  |
| Templete Central            | 114 ± 6 min  | 122 ± 3 min |
| Panteón Asociación Catalana | 104 ± 5 min  | 99 ± 5 min  |

*Tabla 5.18 — Tiempo de entrenamiento (30 000 iteraciones) por caso y técnica (dataset DJI), con las mismas imágenes y la misma resolución para las dos técnicas en cada edificio (las condiciones de la Tabla 5.7). Promedio ± desvío de tres corridas. Las corridas compartieron el equipo con otro proceso, por lo que los valores absolutos son orientativos. El tiempo de procesamiento no es una métrica definida para H4 (Capítulo 4, sección 4.3.5), por lo que no se compara aquí entre dispositivos. Fuente: [`analyze_paired_retraining.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_paired_retraining.py#scripts).*

Las conclusiones sobre el tiempo de procesamiento de cada técnica son ambiguas: en Los Paraguas NeRF fue más lenta que Splatfacto, en el Templete Central fue algo más rápida y en el Panteón las dos técnicas quedaron prácticamente a la par (Tabla 5.18). 

**<u>5.10 Síntesis por hipótesis</u>**

Para cerrar este capítulo se propone un repaso por cada una de las hipótesis y las conclusiones preliminares a las cuales podemos llegar a partir del análisis de los resultados. 

**H1 — Especialización por técnica:** Esta hipótesis está parcialmente confirmada, y presenta matices que no han sido identificados al momento de su planteo. Mientras que SfM se posiciona como la técnica más compatible con una integración BIM, 3DGS tiene bondades como:

1. Su calidad visual y su fidelidad con el registro del dataset original

2. Su output liviano en formato .splat que puede editarse posteriormente en SuperSplat y disponibilizarse en formato web utilizando Play Canvas.

Teniendo en cuenta estos dos aspectos 3DGS se posiciona como la mejor candidata para la generación de un archivo digital de preservación de patrimonio. NeRF por su lado quedó por debajo en la representación de los tres edificios. Dos partes del enunciado no se confirmaron. La primera es el peso: la hipótesis anticipaba que SfM daría los archivos más livianos y dio los más pesados en los tres edificios (entre 0,8 y 4 GB la malla, contra unos 168 MB de NeRF y entre 52 y 75 MB de 3DGS; Tabla 5.17). Ese peso corresponde a la malla en formato .obj sin comprimir. La segunda es el fotorrealismo de NeRF, que quedó por debajo de 3DGS en los tres edificios (Tabla 5.7). 

**H2 — Preprocesamiento:** Esta hipótesis no queda confirmada. La eliminación de distractores empeoró las métricas de reconstrucción en las dos técnicas. El aislamiento del edificio con máscaras dio resultados dispares: medido solo sobre el edificio, en Gaussian Splatting hubo una mejora leve (1,2 dB) y en NeRF el resultado no fue concluyente. Esa mejora, obtenida en una sola técnica, un solo edificio y una sola corrida, no alcanza para afirmar que el preprocesamiento mejora la reconstrucción, y tiene un costo: el entrenamiento demora alrededor del doble y la escena pierde su entorno.

**H3 — Complejidad geométrica:** Esta hipótesis está confirmada para NeRF, pero no para Gaussian Splatting, donde el rendimiento no bajó en orden con la complejidad (en el Panteón fue mejor que en el Templete), así que podemos decir que la hipótesis queda parcialmente confirmada. 

**H4 — Dataset multi-dispositivo:** Esta hipótesis queda parcialmente confirmada. A favor: en los dos edificios el dataset híbrido se integró en un único modelo cuando las imágenes comparten cámara, y el modelo entrenado con el híbrido rindió casi igual que el especializado en las vistas de cada dispositivo (una pérdida de entre 0,2 y 1,4 dB), aunque en las de la Insta360 la calidad fue baja en todos los entrenamientos. A pesar de esto: combinar dispositivos no mejoró la calidad de las vistas del dron, la cobertura reconstruida del edificio no pudo medirse, y el registro resultó sensible a la configuración de cámaras y costoso en tiempo (entre 14 y 41 horas). La evidencia de render corresponde a una sola técnica, Gaussian Splatting. Por simplicidad y costo de procesamiento, el pipeline definitivo mantiene la captura con un único dispositivo.

**H5 — Compatibilidad web y reproducibilidad:** Esta hipótesis queda parcialmente confirmada. Se confirmó para Gaussian Splatting, cuyos modelos se cargan en el visor web publicado sin conversión (sección 5.6). No se cumplió para la malla de SfM ni para NeRF, que necesitan una conversión previa, y la reproducibilidad por terceros no se evaluó. SfM fue, de todos modos, la base de las otras dos técnicas: aporta las poses de cámara y la nube de puntos con las que se entrenan NeRF y 3DGS, y su nube de puntos densa también se publica en el visor del archivo digital. La evidencia marca algo que anticipamos en la hipótesis y es que cada técnica cuenta con una especialización y un nivel de compatibilidad distinto. En la hipótesis se plantea que alguna de estas técnicas va a presentar mayor compatibilidad (como sucedió con 3DGS), mientras que otras van a quedar completamente descartadas (como el caso de NeRF). 

**<u>5.11 Conclusiones del capítulo</u>**

Se puede afirmar que los experimentos que se plantearon en el Capítulo 4 se pudieron ejecutar, con excepción de la validación de reproducibilidad por terceros prevista en B5, si bien no todos los resultados acompañaron las hipótesis que se plantearon, lo cierto es que todas las conclusiones obtenidas nos permitieron tener un entendimiento de las tres técnicas de reconstrucción que son eje de este estudio y comprender cómo cada una podría colaborar de forma distinta en la conformación de un pipeline único. 

Estos resultados, junto con las limitaciones y sus conclusiones, se traducen en el Capítulo 6 en un pipeline definitivo documentado y en criterios prácticos de selección de técnica según el objeto patrimonial a relevar.
