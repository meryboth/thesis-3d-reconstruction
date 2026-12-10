Este capítulo tiene como finalidad profundizar acerca del diseño experimental de la investigación de esta tesis. El foco va a ser detallar en profundidad las hipótesis que se sugieren de forma resumida durante el Capítulo 1, entender las variables que entran en juego al momento de definir las conclusiones de cada uno de los experimentos, las métricas que van a evaluarse de forma aplicada y entender en profundidad cómo está conformado el software elegido para la ejecución del pipeline y por qué se eligió ese stack tecnológico.

Es fundamental comprender el rol que ocupan dentro de este diseño experimental los tres casos de estudio elegidos, (Los Paraguas de Amancio Williams, el templete del Sexto Panteón de Chacarita y el Panteón de la Asociación Catalana de Socorros Mutuos (Montepío de Montserrat), también dentro del cementerio de la Chacarita), que conteniendo un nivel de complejidad arquitectónica variable entran en juego dentro de este experimento para ofrecernos un panorama más completo sobre el potencial de los algoritmos de reconstrucción en tres dimensiones. Este capítulo opera como un puente de conexión entre el Capítulo 2 donde planteamos el marco teórico, el Capítulo 3 donde profundizamos acerca de los casos de estudio y la adquisición de datos, y el Capítulo 5 donde ya se profundizan con mayor detalle los resultados obtenidos.

<h2 id="cap4-4-1">4.1 Hipótesis operacionales</h2>

A continuación se especifican las hipótesis operacionales de esta investigación, con afirmaciones específicas, falsificables y medibles que van a guiar el curso de cada uno de los experimentos con el fin de lograr validación.

**H1 — Especialización por técnica**

En lugar de una técnica dominante en términos absolutos, se hipotetiza que SfM, NeRF y 3DGS se especializan según el criterio de uso considerado: el método de fotogrametría SfM ofrece mayor interoperabilidad con flujos de trabajo BIM/HBIM y archivos de menor peso, lo que habilita la creación de un archivo digital de patrimonio arquitectónico argentino; NeRF ofrece la síntesis de vistas fotorrealista de mejor calidad para producción audiovisual y documentales patrimoniales; y 3D Gaussian Splatting ofrece el mejor desempeño de renderizado en tiempo real para entornos interactivos y motores de videojuegos.

La comparación de los casos de estudio permitirá identificar estas diferencias y establecer criterios prácticos para la selección de SfM, NeRF o 3DGS según las características del patrimonio arquitectónico a documentar y el uso previsto del modelo resultante.

> **Criterio de contrastación**: *H1 será evaluada mediante la comparación de SfM, NeRF y 3DGS en los criterios de uso que nombra la hipótesis: interoperabilidad con BIM, peso de archivo, calidad de la síntesis de vistas y renderizado en tiempo real.*

**H2 — Preprocesamiento**

La aplicación de un pipeline de limpieza y preprocesamiento de imágenes —que incluya eliminación de fondos irrelevantes y eliminación de distractores que puedan alterar la interpretación del edificio como personas, aves o vehículos— produce mejoras medibles en la calidad de la reconstrucción respecto al uso de las imágenes crudas.

Esta hipótesis será contrastada sobre un único caso de estudio, el Templete Central, comparando los resultados obtenidos a partir del dataset original con aquellos generados a partir del mismo dataset luego de aplicar el pipeline de preprocesamiento propuesto.

> **Criterio de contrastación**: *Se seleccionará un único caso de estudio y se procesará a partir de tres versiones del mismo conjunto de imágenes: el dataset original (raw), el dataset sin distractores y el dataset con máscara de fondo. Los resultados obtenidos serán comparados mediante indicadores cuantitativos y cualitativos de calidad, con el objetivo de determinar si el preprocesamiento produce mejoras y en qué aspectos estas resultan más significativas.*

**H3 — Complejidad geométrica**

La complejidad geométrica y ornamental del objeto relevado influye negativamente en la calidad de las reconstrucciones: se espera que los edificios de geometría más simple den resultados de mayor calidad, y que esa calidad baje a medida que aumentan la complejidad, el detalle y la ornamentación.

Esta hipótesis será contrastada mediante los tres casos de estudio seleccionados, correspondientes a niveles de complejidad arquitectónica baja, media y alta.

> **Criterio de contrastación**: *Se compararán los resultados obtenidos para los tres casos de estudio, clasificados según niveles de complejidad arquitectónica baja, media y alta. Se analizará si el aumento de la complejidad geométrica y ornamental se corresponde con una disminución de la calidad de las reconstrucciones, considerando indicadores cuantitativos y cualitativos comunes a los casos evaluados.*

**H4 — Dataset multi-dispositivo**

Un dataset de captura compuesto por imágenes provenientes de dispositivos con configuraciones de lente diversas —un drone y una cámara de acción— puede integrarse en un único pipeline de reconstrucción sin degradar significativamente la calidad del modelo obtenido respecto a un dataset de un único dispositivo, y puede mejorar la cobertura angular de la obra relevada.

Esta hipótesis será evaluada en la etapa de SfM y en la calidad de render, sobre el Templete Central y el Panteón de la Asociación Catalana, los dos casos relevados con ambos dispositivos (DJI Neo 2 e Insta360 X5). En cada edificio se comparan tres composiciones del dataset: solo drone, solo cámara y combinado.

> **Criterio de contrastación**: *Se comparará el desempeño de SfM entre el dataset obtenido mediante un único dispositivo y los datasets compuestos por imágenes provenientes de diferentes dispositivos. La comparación considerará la capacidad de SfM para estimar y registrar correctamente las cámaras, la completitud de la reconstrucción y la presencia de errores o zonas no reconstruidas. El análisis permitirá determinar si la utilización de datasets híbridos representa una ventaja o una limitación para la reconstrucción geométrica inicial.*

**H5 — Compatibilidad web y reproducibilidad del pipeline**

Los archivos de output del pipeline son compatibles con su visualización en plataformas web de acceso abierto sin conversión adicional ni hardware especializado, y el pipeline completo —desde la captura hasta la edición del modelo final— es reproducible por terceros a partir de la documentación y de los archivos de configuración exportables de cada herramienta utilizada.

Esta hipótesis será evaluada a partir de los resultados obtenidos para los tres casos de estudio, comparando las posibilidades y limitaciones de publicación web de los modelos generados mediante cada una de las técnicas.

> **Criterio de contrastación**: *Los resultados obtenidos mediante SfM, NeRF y 3DGS para los tres casos de estudio serán evaluados en función de su aptitud para formar parte de un archivo digital de acceso web. Se considerarán aspectos como la compatibilidad con visores web, la facilidad de publicación y acceso, el rendimiento durante la visualización y la calidad de representación obtenida. La comparación permitirá identificar qué técnica y tipo de resultado resulta más adecuado para este propósito.*

<h2 id="cap4-4-2">4.2 Casos de estudio y su rol en el diseño experimental</h2>

Los tres casos de estudio seleccionados cumplen funciones diferenciadas dentro del diseño experimental, de acuerdo con las hipótesis planteadas. En lugar de aplicar la totalidad de los experimentos sobre los tres edificios, cada hipótesis se evalúa sobre los casos necesarios para responder a la pregunta específica que plantea. Esta estrategia permite reducir la cantidad de procesamientos y mantener un alcance experimental acorde con los objetivos de la investigación.

Los casos fueron seleccionados originalmente por presentar diferentes características geométricas y ornamentales, permitiendo establecer tres niveles relativos de complejidad arquitectónica: baja, media y alta. Esta diferenciación constituye la variable principal para la evaluación de H3 y, al mismo tiempo, permite analizar en H1 el comportamiento de las tres técnicas frente a objetos arquitectónicos de características diferentes.

H1 se evalúa sobre los tres casos de estudio mediante la comparación de los resultados obtenidos con SfM, NeRF y 3DGS, con el objetivo de identificar las ventajas, limitaciones y posibles aplicaciones de cada técnica según las características del objeto arquitectónico.

H3 utiliza los tres casos de estudio y su clasificación en niveles de complejidad baja, media y alta. La comparación permite analizar si el incremento de la complejidad geométrica y ornamental se relaciona con una disminución de la calidad de las reconstrucciones obtenidas.

Para H2, vinculada con la incidencia del preprocesamiento de las imágenes, se selecciona el **Templete Central** como único caso de experimentación. Sobre este edificio se comparan los resultados obtenidos a partir del dataset original y de su versión preprocesada, manteniendo constantes las restantes condiciones de procesamiento.

H4 compara, sobre un mismo edificio, datasets obtenidos mediante diferentes estrategias de captura: solo DJI Neo 2, solo Insta360 X5 y un dataset híbrido compuesto por imágenes de ambos. La comparación se realiza en el Templete Central y en el Panteón de la Asociación Catalana, y busca determinar la incidencia que puede tener la combinación de dispositivos sobre la reconstrucción inicial mediante SfM y sobre la calidad del render.

Finalmente, H5 reutiliza los resultados generados mediante SfM, NeRF y 3DGS para los tres casos de estudio, evaluándolos desde la perspectiva de su compatibilidad y aptitud para la publicación en un archivo digital de patrimonio arquitectónico de acceso web. Esta instancia no requiere generar nuevas reconstrucciones, sino analizar los modelos obtenidos en las etapas anteriores según criterios específicos de publicación, acceso, rendimiento y calidad de representación.

|                                          | **Los Paraguas** | **Sexto Panteón** | **Asociación Catalana** |
| ---------------------------------------- | ---------------- | ----------------- | ----------------------- |
| **SfM**                                  | ✓                | ✓                 | ✓                       |
| **NeRF**                                 | ✓                | ✓                 | ✓                       |
| **3DGS**                                 | ✓                | ✓                 | ✓                       |
| **Preprocesamiento raw vs. curado (H2)** | —                | ✓                 | —                       |
| **Dataset homogéneo/híbrido – SfM (H4)** | Homogéneo        | Híbrido           | Híbrido                 |
| **Evaluación web (H5)**                  | ✓                | ✓                 | ✓                       |

*Tabla 4.1 — Matriz de relación entre casos de estudio, técnicas y benchmarks experimentales.*

<h2 id="cap4-4-3">4.3 Variables del experimento</h2>

<h3 id="cap4-4-3-1">4.3.1 Variable independiente principal: el algoritmo de reconstrucción</h3>

La variable independiente principal es la técnica de reconstrucción 3D utilizada, con tres niveles: (1) fotogrametría SfM+MVS, (2) NeRF, y (3) 3D Gaussian Splatting. Las tres técnicas se implementan sobre un único framework unificado, RealityScan y COLMAP ([Schönberger y Frahm, 2016](#ref-schonberger-2016-sfm)) desde Nerfstudio ([Tancik et al., 2023](#ref-tancik-2023)) para SfM (eligiendo el resultado con mejor matches entre cantidad de imágenes del dataset y poses y cámaras registradas en el procesamiento) y Nerfstudio con Nerfacto y Splatfacto para generar el procesamiento NeRF y el Gaussian Splatting a partir de esa misma estructura de nube de puntos y posicionamiento de cámaras. Esta variable define los benchmarks B1 (sobre el caso de referencia) y B3 (sobre los tres casos de estudio), que constituyen el aporte central de la investigación.

<h3 id="cap4-4-3-2">4.3.2 Variable de complejidad geométrica</h3>

Como variable independiente adicional se introduce la complejidad geométrica y ornamental del caso de estudio, con tres niveles ordinales: baja (Los Paraguas), media (templete de Chacarita) y alta (Panteón de la Asociación Catalana de Socorros Mutuos), siguiendo la caracterización cualitativa desarrollada en el Capítulo 3. Esta variable, cruzada con la variable de técnica, define el benchmark B3 y constituye la operacionalización experimental de H3.

<h3 id="cap4-4-3-3">4.3.3 Variable de composición del dataset (multi-dispositivo)</h3>

Como variable independiente adicional se introduce la composición del dataset de entrada, con tres niveles: (1) solo drone (DJI Neo 2), (2) solo cámara (Insta360 X5), y (3) combinado (drone + cámara, homogeneizado en resolución y relación de aspecto según el protocolo del Capítulo 3, sección 3.6.3). Para el dataset combinado se suma como condición la asignación de cámaras en el registro SfM, con tres valores: una cámara por imagen, una por dispositivo y una sola compartida por todas las imágenes. Esta variable, evaluada sobre el Templete Central y el Panteón de la Asociación Catalana, define el benchmark B4 y constituye la operacionalización experimental de H4.

<h3 id="cap4-4-3-4">4.3.4 Variables independientes secundarias</h3>

Preprocesamiento del dataset: presencia o ausencia del pipeline de ComfyUI, evaluada sobre el caso de referencia. Niveles: Dataset A (raw) vs. Dataset B (curado) vs Dataset C (Máscara). Define el benchmark B2.

Densidad de muestreo (fps): la cadencia de extracción de fotogramas del video de captura fue de dos por segundo en el Templete y el Panteón y de uno por segundo en Los Paraguas (Capítulo 3, sección 3.6.4). Se mantuvo fija dentro de cada edificio y no se trató como variable experimental (sección 4.3.6). No se incluye una comparación experimental entre distintas densidades de muestreo, dado el tiempo y el costo computacional que implicaría ejecutar múltiples niveles sobre el hardware disponible (sección 4.4.1).

Herramienta de reconstrucción: el pipeline utiliza una única herramienta por función en todos los benchmarks —RealityScan y COLMAP para SfM y Nerfstudio como framework unificado para NeRF y 3DGS—, seleccionada por su compatibilidad con el hardware disponible (sección 4.4.1). No se incluye una comparación experimental entre herramientas alternativas.

<h3 id="cap4-4-3-5">4.3.5 Variables dependientes (métricas de evaluación)</h3>

**PSNR (Peak Signal-to-Noise Ratio):** calidad visual de las vistas sintetizadas respecto a imágenes de referencia no utilizadas en el entrenamiento. Unidad: dB. A mayor valor, mejor calidad.

**SSIM (Structural Similarity Index Measure):** similitud estructural entre vistas sintetizadas y de referencia ([Wang et al., 2004](#ref-wang-2004)). Rango: 0–1. A mayor valor, mejor similitud perceptual.

**LPIPS (Learned Perceptual Image Patch Similarity):** distancia perceptual entre vistas sintetizadas y de referencia, calculada con una red neuronal ya entrenada ([Zhang et al., 2018](#ref-zhang-2018)). A menor valor, mayor parecido.

**Fidelidad geométrica (análisis cualitativo):** comparación visual entre el modelo reconstruido y el edificio real, orientada a identificar qué zonas o elementos arquitectónicos fueron reproducidos con fidelidad y cuáles presentan pérdida de detalle, distorsión o ausencia de registro. No se expresa como valor numérico ni se compara contra mediciones dimensionales; se documenta de forma descriptiva, por caso de estudio y por técnica. Aplicable a las tres técnicas por igual.

**Tiempo de procesamiento:** duración total del entrenamiento de cada técnica de reconstrucción. Unidad: minutos. Medido en el entorno de hardware definido en la sección 4.4.

**Peso del archivo de output:** tamaño del modelo final en su formato de distribución estándar. Unidad: MB. Formatos evaluados: .obj con su textura (SfM), .SPLAT o .PLY exportado y comprimido con SuperSplat (3DGS), pesos del MLP exportados (NeRF).

**Tasa de fallos:** clasificada en fallo catastrófico, fallo parcial e inestabilidad de convergencia, conforme a la clasificación introducida en el Capítulo 2 (sección 2.6.3) y operacionalizada en el protocolo de registro de la sección 4.9. Esta métrica es central para la evaluación de H3 y H4.

**Cobertura reconstruida:** porcentaje de la superficie del edificio efectivamente representada en el modelo, sin huecos ni regiones vacías. Unidad: %. Métrica prevista para la evaluación de H4 (dataset multi-dispositivo). No pudo medirse por falta de una referencia geométrica de control, por lo que H4 se evalúa con la tasa de registro SfM y las métricas de render.

**Checklist de compatibilidad web y reproducibilidad:** métrica cualitativa binaria (cumple / no cumple) por ítem, aplicada en el benchmark B5 para evaluar H5. Se detalla en la sección 4.5.

<h3 id="cap4-4-3-6">4.3.6 Variables controladas</h3>

Las siguientes variables se mantienen constantes dentro de cada benchmark para garantizar la comparabilidad de los resultados: dataset de entrada (mismo conjunto de imágenes del caso o casos de estudio correspondientes a cada benchmark, salvo en B4, donde la composición del dataset es la variable manipulada); densidad de muestreo (fija dentro de cada edificio, sección 4.3.4); herramienta de reconstrucción (Nerfstudio para NeRF y 3DGS, COLMAP o RealityScan para la etapa de SfM según el dataset, Tabla 4.5, y SuperSplat para la edición y exportación de los modelos 3DGS; sección 4.4.3); condiciones de captura (protocolo definido en el Capítulo 3, secciones 3.6.1 a 3.6.3, aplicado de forma homogénea a los tres edificios); entorno de hardware (especificado en la sección 4.4); y parámetros de entrenamiento en los valores por defecto de cada herramienta, salvo indicación explícita.

<h2 id="cap4-4-4">4.4 Entorno de hardware y software</h2>

<h3 id="cap4-4-4-1">4.4.1 Hardware</h3>

El hardware disponible para esta investigación corresponde a una configuración de uso general (consumer-grade), sin acceso a infraestructura de cómputo de alta performance ni a GPU de nivel profesional. Esta condición es una limitación reconocida en el Capítulo 1 y es consistente con el objetivo de la tesis de evaluar las técnicas en condiciones de recursos limitados, representativas del contexto de equipos técnicos de gestión patrimonial en Argentina. La Tabla 4.2 detalla las especificaciones del equipo utilizado, tomadas de la caracterización de hardware presentada en el Capítulo 2 (Tabla 2.2).

| Componente             | Especificación                                           |
| ---------------------- | -------------------------------------------------------- |
| Equipo                 | ASUS ROG Zephyrus G14 GA401IV                            |
| Sistema operativo      | Microsoft Windows 11 Home, 64 bits                       |
| Procesador             | AMD Ryzen 9 4900HS                                       |
| Núcleos / hilos        | 8 núcleos / 16 procesadores lógicos                      |
| Frecuencia reportada   | 3,0 GHz                                                  |
| Memoria RAM            | 16 GB DDR4 a 3200 MHz                                    |
| GPU dedicada           | NVIDIA GeForce RTX 2060 Max-Q (6 GB VRAM)                |
| GPU integrada          | AMD Radeon Graphics                                      |
| Almacenamiento         | SSD Intel NVMe de 1 TB (953,86 GB de capacidad efectiva) |
| Resolución de pantalla | 1920 × 1080                                              |

*Tabla 4.2 — Hardware utilizado en los experimentos.*

La GPU dedicada (NVIDIA GeForce RTX 2060 Max-Q, 6 GB de VRAM) constituye la principal restricción operativa del entorno: los entrenamientos de NeRF y 3DGS son sensibles a la memoria disponible, por lo que se anticipa que esta limitación incida en la tasa de fallos catastróficos —particularmente ante los casos de estudio de mayor complejidad geométrica (B3) o ante el dataset combinado del benchmark B4—. Esta consideración se retoma en las limitaciones del diseño experimental (sección 4.10).

El entrenamiento de los tres modelos (COLMAP/Nerfstudio para SfM, nerfacto para NeRF, splatfacto para 3DGS) se ejecuta íntegramente sobre este hardware local. Google Colab (sección 4.4.3) se utiliza exclusivamente en la etapa posterior de análisis y comparación de resultados, y no modifica el perfil de hardware ni las limitaciones de cómputo descriptas en esta sección.

<h3 id="cap4-4-4-2">4.4.2 Equipos de captura</h3>

El Capítulo 3 detalla el protocolo de captura completo; se resumen aquí las especificaciones técnicas relevantes para la interpretación de los resultados experimentales.

| Dispositivo          | Especificaciones clave                                                                                                                                                                                                                                   | Uso en el pipeline                                                                        |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| DJI Neo 2 (drone)    | Sensor CMOS de 1/2″, 12 MP (4000×3000 px); lente 16,5 mm equiv., f/2.2; FOV 119,8°; video 4K (3840×2160) hasta 60 fps; gimbal biaxial + RockSteady; GPS/Galileo/BeiDou; autonomía máxima 19 min (Cap. 2, Tabla 2.3).                                     | Cobertura aérea en recorridos de bucle a distintas alturas (Cap. 3, sección 3.6.1).       |
| Insta360 X5 (cámara) | Video 360° de hasta 8K; resolución efectiva media por dirección al distribuirse sobre toda la esfera; usada en modo gran angular (no panorámico) para esta investigación; formato de salida 16:9, 4K, 60 fps (Cap. 2, Tabla 2.4; Cap. 3, sección 3.6.3). | Registro complementario a nivel peatonal y de media altura, fachadas y entorno inmediato. |

*Tabla 4.3 — Equipos de captura utilizados en la generación de los datasets.*

<h3 id="cap4-4-4-3">4.4.3 Software y herramientas del pipeline</h3>

El pipeline utiliza una única herramienta por función para NeRF y 3DGS, mientras que para la etapa de SfM permite seleccionar el mejor resultado entre COLMAP (integrado en Nerfstudio) y RealityScan, basándose en la mayor cantidad de imágenes coincidentes y poses de cámara registradas correctamente. Se admiten dos herramientas porque no dieron el mismo registro sobre los mismos datasets: en el Templete Central el registro que se pudo usar fue el de RealityScan, y en Los Paraguas y el Panteón, el de COLMAP (Capítulo 5, Tabla 5.7). Nerfstudio opera como framework unificado para las tres técnicas —integrando el resultado de SfM para los modelos nerfacto (NeRF) y splatfacto (3DGS)—, lo que garantiza la compatibilidad con el hardware disponible (sección 4.4.1).

| Función en el pipeline                              | Herramienta                              | Notas                                                                                                                                                                                                                                                                                                   |
| --------------------------------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| SfM (estimación de poses y nube de puntos dispersa) | COLMAP (vía Nerfstudio) o RealityScan | Se selecciona la herramienta que logre el mejor registro de cámaras para alimentar el flujo de Nerfstudio.                                                                                                                                                                                              |
| NeRF                                                | Nerfstudio — modelo nerfacto             | Entrenamiento y renderizado de vistas sintetizadas para el cálculo de PSNR/SSIM.                                                                                                                                                                                                                        |
| 3D Gaussian Splatting                               | Nerfstudio — modelo splatfacto           | Entrenamiento del modelo de gaussianas a partir de la nube de puntos dispersa de COLMAP.                                                                                                                                                                                                                |
| Edición y exportación de splats                     | SuperSplat                               | Limpieza, recorte de outliers y exportación de los modelos 3DGS a formatos de distribución (.ply / .splat / .ksplat).                                                                                                                                                                                   |
| Preprocesamiento de imágenes                        | ComfyUI                                  | Pipeline de dos procesos (limpieza de distractores y máscara de entrenamiento) definido en el Capítulo 3 (sección 3.7.2).                                                                                                                                                                                             |
| Análisis y comparación de resultados                | Google Colab (notebooks en Python)       | Procesamiento de los registros (logs) y métricas de los cinco benchmarks (PSNR, SSIM, LPIPS, tiempo, tasa de fallos, análisis cualitativo de fidelidad geométrica) y generación de tablas y gráficos comparativos. No se utiliza para el entrenamiento de los modelos (sección 4.4.1). |

*Tabla 4.4 — Herramientas del pipeline de reconstrucción, edición y análisis.*

| Dataset | Herramienta que resolvió el SfM | La otra herramienta sobre el mismo dataset |
| --- | --- | --- |
| Los Paraguas, DJI | COLMAP (vía Nerfstudio) | RealityScan no se probó para el registro; se usó para la malla texturizada |
| Templete Central, DJI | RealityScan (exportado a formato COLMAP) | COLMAP no completó el registro |
| Templete Central, Insta360 | RealityScan | COLMAP reportó un registro casi nulo |
| Panteón Asociación Catalana, DJI | COLMAP (vía Nerfstudio) | RealityScan registró menos imágenes |
| Panteón Asociación Catalana, Insta360 | RealityScan | COLMAP no se corrió |
| Templete Central, híbrido | COLMAP | RealityScan no unió los dos componentes |
| Panteón Asociación Catalana, híbrido | COLMAP | RealityScan no produjo un modelo exportable |

*Tabla 4.5 — Herramienta que resolvió el SfM de cada dataset y resultado de la otra herramienta sobre el mismo dataset.*

*Nota: COLMAP es software libre; RealityScan es software propietario de uso gratuito. Las tasas de registro se presentan en el Capítulo 5 (sección 5.5).*

<h2 id="cap4-4-5">4.5 Estructura de los benchmarks</h2>

Los experimentos se organizan en cinco benchmarks (B1–B5), diseñados de menor a mayor complejidad y articulados de forma que los resultados de los primeros informan el diseño de los siguientes. B2 es un experimento de control ejecutado sobre el caso de referencia (templete de Chacarita) que mide el efecto del preprocesamiento. Los benchmarks B1, B3 y B4 se corren con los fotogramas originales, sin preprocesar. B3 generaliza los resultados de B1 a los tres casos de estudio. B5 no genera nuevas reconstrucciones: valida los outputs ya producidos en B1 y B3. El toolchain (Nerfstudio, COLMAP o RealityScan, SuperSplat) es el mismo en los cinco benchmarks; la herramienta de SfM y la tasa de extracción de cada dataset se detallan en las secciones 4.4.3 y 4.3.4.

**B2 — Benchmark de preprocesamiento ComfyUI**

**Hipótesis asociada:** H2.

**Objetivo:** cuantificar el impacto del pipeline de preprocesamiento ComfyUI en la calidad de la reconstrucción, comparando los modelos generados con el dataset raw (A), el dataset curado (B) y el dataset con máscara (C) para las técnicas de NeRF y Gaussian Splatting, sobre el caso de referencia.

**Variable independiente:** presencia o ausencia del preprocesamiento (Dataset A vs. Dataset B vs. Dataset C).

**Variables controladas:** caso de estudio (Chacarita), técnica (NeRF y 3DGS), herramienta (fija: Nerfstudio/COLMAP, sección 4.4.3), densidad de muestreo (valor fijo, sección 4.3.4).

**Métricas evaluadas:** PSNR, SSIM, LPIPS, evaluación cualitativa de artefactos visuales. En el Dataset C, las métricas se calculan además solo sobre la región del edificio, que es la única que el modelo entrena.

**Procedimiento:** para cada técnica, se ejecuta la reconstrucción con Dataset A, Dataset B y Dataset C por separado, manteniendo todos los demás parámetros constantes. Se comparan los resultados obtenidos dentro de cada técnica.

**Resultados:** ver Capítulo 5, sección 5.3.

**B1 — Benchmark de técnicas sobre el caso de referencia**

**Hipótesis asociada:** H1.

**Objetivo:** comparar el desempeño de las tres técnicas de reconstrucción 3D (SfM, NeRF, 3DGS) sobre el caso de referencia (Chacarita) en las mismas condiciones (mismas imágenes, misma resolución, mismas poses y misma evaluación), validando fidelidad geométrica, calidad visual, eficiencia computacional, peso del archivo y potencial de integración BIM — es decir, para qué sirve mejor cada técnica y en qué es buena cada una, y no solo cuál es superior en términos absolutos.

**Variable independiente:** técnica de reconstrucción (SfM / NeRF / 3DGS).

**Variables controladas:** caso de estudio (Chacarita), dataset de entrada (fotogramas originales, sin preprocesar; las mismas imágenes para NeRF y 3DGS), densidad de muestreo (sección 4.3.4), herramienta (Nerfstudio, con las poses de RealityScan; SuperSplat para la edición de splats en 3DGS), parámetros por defecto.

**Métricas evaluadas:** PSNR, SSIM, tiempo de procesamiento, peso del archivo de output (.obj / .SPLAT / MLP), análisis cualitativo de fidelidad geométrica (zonas bien y mal reproducidas, por técnica), evaluación cualitativa de síntesis de vistas (NeRF) y de renderizado en tiempo real (3DGS).

**Procedimiento:** el dataset se procesa con cada una de las tres técnicas de forma independiente. Los modelos obtenidos se evalúan sobre el mismo conjunto de imágenes de test y cada configuración se corre tres veces reportando también promedio y desvíos, se comparan visualmente con el edificio real y con material fotográfico de referencia —identificando para cada técnica las zonas bien reproducidas y las que presentan pérdida de detalle o inconsistencias—, y se evalúan cualitativamente según el criterio de uso de cada técnica (documentación con potencial de integración BIM para SfM, síntesis de vistas para NeRF, renderizado en tiempo real para 3DGS).

Este benchmark valida H1 en el caso de complejidad media, caracterizando el desempeño de cada técnica según su criterio de uso. Su generalización a los casos de complejidad baja y alta se aborda en el benchmark B3.

**Resultados:** ver Capítulo 5, sección 5.2.

**B3 — Benchmark de escalabilidad ante complejidad geométrica**

**Hipótesis asociada:** H3.

**Objetivo:** evaluar, a partir de los tres casos de estudio definidos en el Capítulo 3, qué técnica de reconstrucción es más compatible con cada nivel de complejidad arquitectónica, y si la divergencia de desempeño entre SfM, NeRF y 3DGS observada en el caso de referencia (B1) se mantiene, se atenúa o se amplifica al variar la complejidad geométrica y ornamental del objeto relevado.

**Variable independiente:** complejidad geométrica del caso de estudio (baja / media / alta), cruzada con la técnica de reconstrucción (SfM / NeRF / 3DGS).

**Variables controladas:** herramienta (Nerfstudio; el SfM de cada edificio según la Tabla 4.5; SuperSplat para la edición de splats en 3DGS), densidad de muestreo (fija dentro de cada edificio, sección 4.3.4), preprocesamiento (ninguno: fotogramas originales), protocolo de captura (Capítulo 3, secciones 3.6.1–3.6.3) aplicado de forma homogénea a los tres edificios.

**Métricas evaluadas:** PSNR, SSIM, tiempo de procesamiento, tasa de fallos (fallo catastrófico / fallo parcial / inestabilidad de convergencia), y análisis cualitativo de fidelidad geométrica (zonas bien y mal reproducidas, por caso de estudio y técnica).

**Procedimiento:** para cada uno de los tres casos de estudio, se procesa el dataset con cada una de las tres técnicas. Los resultados se organizan en una matriz de 3 técnicas × 3 casos de estudio (9 combinaciones), lo que permite tanto la comparación entre técnicas dentro de un mismo caso como la comparación de una misma técnica a través de los tres niveles de complejidad.

Este benchmark constituye, junto con B1, el aporte central de la investigación: sus resultados permiten validar o refutar H3 y responder si la elección de técnica óptima debería condicionarse al tipo de arquitectura a documentar, una pregunta con implicancias directas para la propuesta de pipeline definitivo que se desarrolla en el Capítulo 6.

**Resultados:** ver Capítulo 5, sección 5.4.

**B4 — Benchmark de dataset multi-dispositivo**

**Hipótesis asociada:** H4.

**Objetivo:** evaluar si un dataset combinado (DJI Neo 2 + Insta360 X5) mejora la cobertura de captura y mantiene la calidad de reconstrucción respecto a datasets de un único dispositivo, sobre el Templete Central y el Panteón de la Asociación Catalana.

**Variable independiente:** composición del dataset (solo drone / solo cámara / combinado), sección 4.3.3.

**Variables controladas:** caso de estudio (Templete Central y Panteón de la Asociación Catalana, cada uno por separado), técnica (SfM para el registro y 3DGS para el render; la extensión a NeRF queda fuera del alcance), preprocesamiento (ninguno: fotogramas originales, sin procesar), herramienta (fija: Nerfstudio/COLMAP), densidad de muestreo (valor fijo, sección 4.3.4).

**Métricas evaluadas:** PSNR, SSIM, LPIPS, tasa de registro SfM, evaluación cualitativa de discontinuidades de textura y exposición en las zonas de transición entre las imágenes de cada dispositivo, tasa de fallos.

**Procedimiento:** se arman tres datasets sobre el mismo edificio: uno compuesto únicamente por fotogramas del DJI Neo 2, otro únicamente por fotogramas de la Insta360 X5, y un tercero que combina ambas fuentes tras homogeneizar resolución y relación de aspecto (Capítulo 3, sección 3.6.3). Los tres datasets se procesan de forma independiente con la misma técnica y se comparan entre sí. El registro SfM del dataset combinado se repite con las tres asignaciones de cámara. Sobre el registro del dataset combinado se entrena 3DGS con cada una de las tres composiciones, y los tres modelos se evalúan sobre las mismas imágenes apartadas, separando las vistas de cada dispositivo.

Este benchmark contrasta H4 y aporta evidencia práctica sobre una decisión operativa del protocolo de captura: si conviene combinar sistemáticamente ambos dispositivos para el archivo digital de patrimonio propuesto por esta tesis, o si el aporte de uno de ellos es marginal frente a los riesgos de discontinuidad que introduce la combinación.

**Resultados:** ver Capítulo 5, sección 5.5, que incluye además un hallazgo metodológico sobre la fiabilidad del registro SfM reportado automáticamente por las herramientas de conversión, relevante para el protocolo de registro de fallos de la sección 4.9.

**B5 — Validación de compatibilidad web y reproducibilidad del pipeline**

**Hipótesis asociada:** H5.

Este benchmark no compara niveles de una variable independiente cuantitativa: aplica un protocolo de validación de tipo checklist sobre los modelos ya generados en B1 y B3, por lo que no requiere nuevas corridas de reconstrucción.

**Objetivo:** verificar la compatibilidad de los formatos de output del pipeline con visores web de acceso abierto, y evaluar la reproducibilidad del pipeline completo a partir de la documentación generada.

**Procedimiento:** (a) se cargan en el visor web del archivo digital los modelos de 3DGS exportados con SuperSplat en .SPLAT/.PLY, sin pasos de conversión manual adicionales a los ya contemplados en el pipeline; la malla de SfM y la salida de NeRF se evalúan de forma documental, porque requieren una conversión previa; (b) se documenta el pipeline completo y se exportan los archivos de configuración de cada herramienta (workflow en JSON de ComfyUI, configuración de entrenamiento de Nerfstudio), verificando que esa documentación sea suficiente para repetir cada etapa sin pasos implícitos no registrados.

**Métricas / criterios evaluados:** checklist binario (cumple / no cumple) de carga en visor web por técnica; cantidad de pasos manuales adicionales requeridos, si los hubiera; completitud de la documentación y los archivos de configuración exportados por etapa del pipeline.

Este benchmark valida H5 y responde directamente al objetivo aplicado de la tesis: la viabilidad de un archivo digital de patrimonio argentino accesible en la web y reproducible a partir de su documentación, más allá de la validez experimental de las técnicas de reconstrucción evaluadas en B1–B4.

**Resultados:** ver Capítulo 5, sección 5.6.

<h2 id="cap4-4-6">4.6 Tabla resumen del diseño experimental</h2>

| Benchmark                      | Hip. | Variable independiente                            | Variable controlada                                                 | Métricas                                                               |
| ------------------------------ | ---- | ------------------------------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| B2 — Preproceso                | H2   | Dataset A vs. B vs. C                             | Templete Central, DJI. NeRF y 3DGS. Mismas poses | PSNR, SSIM, LPIPS, artefactos                                                 |
| B1 — Técnicas (caso ref.)      | H1   | SfM / NeRF / 3DGS                                 | Templete Central, DJI. Fotogramas originales. Mismas imágenes, resolución y poses | PSNR, SSIM, tiempo, peso, fidelidad geométrica (cualitativa)           |
| B3 — Complejidad geométrica    | H3   | Complejidad (baja/media/alta) × Técnica           | 3 casos, DJI. Fotogramas originales. SfM y extracción según el edificio | PSNR, SSIM, tiempo, tasa de fallos, fidelidad geométrica (cualitativa) |
| B4 — Dataset multi-dispositivo | H4   | Composición: solo drone / solo cámara / combinado | Templete y Panteón. SfM y 3DGS. Sin preprocesamiento                | PSNR, SSIM, LPIPS, tasa de registro SfM, tasa de fallos                     |
| B5 — Web y reproducibilidad    | H5   | — (validación checklist, no comparativa)          | Modelos ya generados en B1 y B3                                     | Checklist binario, bitácora de reproducibilidad                        |

*Tabla 4.6 — Resumen del diseño experimental: benchmarks, hipótesis, variables y métricas.*

<h2 id="cap4-4-7">4.7 Conjunto de imágenes de test y evaluación</h2>

Para garantizar que las métricas de calidad visual (PSNR, SSIM) se calculen sobre vistas genuinamente no vistas por los algoritmos durante el entrenamiento, se reserva un subconjunto de imágenes de cada caso de estudio como conjunto de test. Este conjunto se selecciona antes de cualquier experimento y se mantiene fuera de todos los pipelines de reconstrucción.

La proporción efectivamente aplicada es la que resulta del modo de partición por fracción de Nerfstudio (`eval_mode="fraction"`, `train_split_fraction=0.9`): el 90% de los fotogramas de cada dataset se utiliza como conjunto de entrenamiento y el 10% restante se reserva como conjunto de evaluación (eval/test) para el cálculo de PSNR y SSIM, seleccionado automáticamente a intervalos regulares sobre el orden de los fotogramas del dataset —lo que en la práctica aproxima la cobertura angular uniforme buscada, dado que el orden de los fotogramas sigue el recorrido de captura—. Este procedimiento es el que efectivamente se aplicó en los benchmarks ejecutados (B1, B3, B4), con una partición fija y reproducible provista por la herramienta.

*Tabla 4.7 — Imágenes de entrenamiento y evaluación por dataset (split 90/10 de Nerfstudio).*

| Caso de estudio             | Dispositivo | Dataset (uso)                 | Total imágenes | Entrenamiento (~90%) | Evaluación (~10%) |
| --------------------------- | ----------- | ----------------------------- | -------------- | -------------------- | ----------------- |
| Los Paraguas                | DJI Neo 2   | único (Nerfacto + Splatfacto) | 707            | 637                  | 70                |
| Templete Central            | DJI Neo 2   | subset (Nerfacto)             | 308            | 278                  | 30                |
| Templete Central            | DJI Neo 2   | full ds8 (Splatfacto)         | 1232           | 1109                 | 123               |
| Templete Central            | Insta360 X5 | único (Nerfacto + Splatfacto) | 306            | ≈276                 | ≈30               |
| Panteón Asociación Catalana | DJI Neo 2   | subset (Nerfacto)             | 302            | 272                  | 30                |
| Panteón Asociación Catalana | DJI Neo 2   | full ds8 (Splatfacto)         | 1506           | 1356                 | 150               |
| Panteón Asociación Catalana | Insta360 X5 | único (Nerfacto + Splatfacto) | 311            | ≈280                 | ≈31               |
| Los Paraguas | DJI Neo 2 | comparación entre técnicas (Nerfacto + Splatfacto) | 305 | 275 | 30 |
| Templete Central | DJI Neo 2 | comparación entre técnicas (Nerfacto + Splatfacto) | 308 | 278 | 30 |
| Panteón Asociación Catalana | DJI Neo 2 | comparación entre técnicas (Nerfacto + Splatfacto) | 302 | 272 | 30 |

*Nota: Las filas «comparación entre técnicas» son los datasets de B1 y B3: Nerfacto y Splatfacto entrenan con las mismas imágenes, a 960×540 (954×535 en el Templete Central), y se evalúan sobre las mismas 30. El resto de las filas corresponde a las corridas originales.*

*Fuente: campo `frames.total_in_json` de [`analyze_camera_trajectories.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_camera_trajectories.py#scripts) (recuento del dataset) contrastado contra `total_paired_frames`/`gt_only_frames` de [`analyze_render_benchmark.py`](https://thesis-3d-reconstruction.vercel.app/?script=analyze_render_benchmark.py#scripts) (recuento efectivo de imágenes de entrenamiento renderizadas vs. imágenes de evaluación no vistas por el modelo). Los subsets de Nerfacto (308/302 imágenes) responden a la limitación de memoria del `ParallelDataManager` descripta en la sección 4.10 frente a los datasets completos usados sin problema por Splatfacto.*

<h2 id="cap4-4-8">4.8 Protocolo de evaluación cualitativa de fidelidad geométrica</h2>

La evaluación de fidelidad geométrica complementa las métricas de calidad de imagen (PSNR, SSIM) con un análisis cualitativo orientado a identificar en qué medida cada modelo reconstruido reproduce fielmente la geometría del edificio relevado, sin recurrir a mediciones dimensionales ni a comparaciones cuantitativas contra una nube de puntos de referencia.

El protocolo consiste en una inspección visual comparativa entre el modelo 3D obtenido y el edificio real —apoyada en fotografías de referencia y en el conocimiento directo del caso adquirido durante el relevamiento descrito en el Capítulo 3—, realizada de forma independiente para cada técnica y caso de estudio. Para cada modelo se documentan de forma descriptiva: (a) las zonas o elementos arquitectónicos reconstruidos con fidelidad, y (b) las zonas o elementos que presentan pérdida de detalle, distorsión, ausencia de registro o inconsistencias respecto al edificio real.

Este análisis no produce un valor numérico ni una clasificación fija por caso; su resultado es un registro cualitativo, por edificio y por técnica, de fortalezas y debilidades geométricas observadas, que se presenta y discute en el Capítulo 5.

En la práctica, el protocolo se instrumentó mediante dos artefactos generados automáticamente a partir de los datasets y resultados ya obtenidos: (a) grillas comparativas *Foto original | Nerfacto | Splatfacto* sobre 5 fotogramas equiespaciados del recorrido de captura, por sitio y por dispositivo ([`build_fidelity_comparisons.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_fidelity_comparisons.py#scripts), salida en `00-auditoria/fidelidad-geometrica/`); y (b) capturas de cobertura de la malla SfM tomadas directamente sobre el modelo texturizado en CloudCompare/RealityScan (no atadas a una pose de cámara puntual), disponibles para Los Paraguas y el Templete Central; para el Panteón Asociación Catalana la inspección se hizo sobre la nube de puntos densa.

El análisis cualitativo completo resultante de este protocolo —caso por caso y técnica por técnica, con las imágenes comparativas correspondientes— se presenta y discute íntegramente en el Capítulo 5 (secciones 5.2 y 5.4).

<h2 id="cap4-4-9">4.9 Protocolo de registro de fallos</h2>

Con el fin de operacionalizar la métrica de tasa de fallos introducida en el Capítulo 2 (sección 2.6.3) y necesaria para evaluar H3 y H4, se define el siguiente protocolo de registro, aplicado a cada corrida de reconstrucción en los benchmarks B1 a B4 (B5 no genera nuevas corridas de reconstrucción, ya que reutiliza los modelos de B1 y B3):

**Fallo catastrófico:** el proceso de reconstrucción no llega a producir un output válido (por ejemplo, agotamiento de memoria de GPU, error de dependencias, o divergencia irrecuperable del optimizador). Se registra como fallo catastrófico y no se computan métricas de calidad para esa corrida.

**Fallo parcial:** el proceso produce un output, pero este presenta artefactos severos —huecos, floaters (elementos flotantes sin correspondencia geométrica real), regiones no reconstruidas— que lo vuelven inutilizable para los fines de documentación patrimonial, aun cuando las métricas de PSNR/SSIM puedan no reflejar completamente esta condición. Este juicio se realiza mediante inspección visual cualitativa siguiendo una rúbrica binaria (utilizable / no utilizable).

**Inestabilidad de convergencia:** el proceso completa la reconstrucción, pero requiere reinicios, ajuste manual de hiperparámetros o un número de iteraciones significativamente mayor al esperado para alcanzar un resultado estable. Se registra el número de reinicios y los ajustes realizados.

Cada corrida genera un registro (log) con: caso de estudio, técnica, herramienta, configuración de parámetros, resultado de la clasificación anterior y, si corresponde, las métricas de calidad obtenidas. Esta bitácora es la fuente de datos para el análisis de tasa de fallos en el Capítulo 5, particularmente relevante para contrastar los criterios de aceptación de H3 y H4. El nivel de detalle del registro no es el mismo en todas las corridas: de las corridas iniciales se conservan el log de salida y el archivo de configuración de cada modelo, pero no la línea de comando con la que se lanzaron. De las corridas de reentrenamiento (Tablas 5.2, 5.7, 5.11 y 5.13) se conserva además el comando completo de cada una y el script que las relanza.

<h2 id="cap4-4-10">4.10 Limitaciones del diseño experimental</h2>

**Hardware consumer-grade.** Los tiempos de procesamiento reportados están condicionados por el hardware disponible (GPU RTX 2060 Max-Q, 6 GB de VRAM, sin acceso a nivel profesional) y no son directamente extrapolables a entornos de producción con hardware de mayor performance. Esta limitación es explicitada en el Capítulo 1 y los resultados de tiempo deben interpretarse como indicativos, no como valores absolutos; adicionalmente, se anticipa que la memoria de GPU disponible incida en la tasa de fallos catastróficos ante los casos de alta complejidad geométrica (B3) y ante el dataset combinado del benchmark B4. El uso de Google Colab se limita a la etapa de análisis de resultados (sección 4.4.3) y no atenúa esta limitación, dado que el entrenamiento de los modelos se ejecuta íntegramente en el hardware local.

**Toolchain fijo, sin comparación de herramientas.** El diseño experimental no genera evidencia propia sobre si Nerfstudio, COLMAP, RealityScan y SuperSplat son las opciones de mejor desempeño frente a alternativas como Meshroom, Instant-NGP o Postshot; la elección se basa en criterios de compatibilidad con el hardware disponible y de practicidad de un framework unificado para las tres técnicas, y no en una comparación empírica dentro de esta tesis.

**Densidad de muestreo fija, sin comparación experimental.** Los videos se grabaron a 60 fps (50 en Los Paraguas) y los fotogramas se extrajeron a dos por segundo (uno en Los Paraguas). No se comparó el efecto de otras tasas de extracción, y que no haya sido la misma en los tres edificios es una limitación de la comparación entre ellos (B3).

**Nerfacto entrenado sobre subconjuntos de imágenes.** En el Templete Central y el Panteón, el componente de Nerfstudio que carga las imágenes durante el entrenamiento de Nerfacto (`ParallelDataManager`) agotó la memoria disponible con los datasets completos del dron, de más de mil imágenes. Por eso Nerfacto se entrenó con un subconjunto de aproximadamente una de cada cuatro imágenes en el Templete y una de cada cinco en el Panteón, mientras que Splatfacto admitió los datasets completos a menor resolución. La comparación entre técnicas de B1 y B3 usa las mismas imágenes para las dos (Tabla 4.7), de modo que esta diferencia no la afecta.

**Herramienta de SfM distinta según el edificio.** Las poses de Los Paraguas y del Panteón se resolvieron con COLMAP y las del Templete Central con RealityScan (Tabla 4.5). Dentro de cada edificio las técnicas comparten las mismas poses, pero la comparación entre edificios (B3) no parte de la misma herramienta.

**Vuelos distintos en el dataset solo DJI y en el híbrido.** Las imágenes de dron de cada dataset híbrido provienen de los vuelos del 9 de agosto, y el dataset solo DJI, de un vuelo posterior y más largo (23 de agosto en el Templete Central, 22 de agosto en el Panteón). La comparación de registro entre «solo DJI» e «híbrido» no parte entonces de las mismas imágenes de dron. El experimento de render no tiene esta diferencia, porque sus tres entrenamientos usan el mismo registro híbrido. 

**Benchmark de preprocesamiento (B2) ejecutado solo sobre el caso de referencia.** El pipeline de ComfyUI diseñado en el Capítulo 3 (sección 3.7.2) se corrió sobre el caso de complejidad media (Chacarita), produciendo el Dataset B curado y permitiendo contrastar H2 experimentalmente (sección 4.5, B2; resultados en el Capítulo 5, sección 5.3). Los datasets usados en B1, B3 y B4 corresponden a la extracción directa del video de captura, sin este preprocesamiento, en los tres casos. La incidencia del preprocesamiento sobre la calidad de reconstrucción en esos otros dos casos, y su posible interacción con la complejidad geométrica del objeto (una posibilidad coherente con la lógica de H3), queda fuera del alcance de esta tesis.

**Alcance acotado del benchmark de dataset multi-dispositivo.** B4 se ejecuta sobre dos casos de estudio (Templete Central y Panteón de la Asociación Catalana), en la etapa de registro SfM y con una sola técnica de render (3DGS); su extensión a NeRF y a Los Paraguas queda fuera del alcance, lo que limita la generalización de los resultados de H4.

**Parámetros por defecto.** Los experimentos utilizan los parámetros por defecto de cada herramienta, salvo indicación explícita. Esta decisión garantiza reproducibilidad y comparabilidad, pero implica que los resultados podrían mejorar con configuraciones optimizadas para cada caso de estudio específico.

**Evaluación geométrica cualitativa, sin métrica cuantitativa.** La fidelidad geométrica de los modelos se evalúa mediante inspección visual comparativa contra el edificio real, sin mediciones dimensionales ni contraste contra una nube de puntos de referencia (TLS u otro relevamiento de control). Esta decisión evita la necesidad de equipamiento de relevamiento adicional no disponible para esta investigación, pero introduce un grado de subjetividad en la identificación de zonas bien o mal reproducidas, dado que el juicio es realizado por una única investigadora sin verificación cruzada por un segundo evaluador. Los resultados de este análisis deben interpretarse como una caracterización descriptiva y no como una medición objetiva de exactitud geométrica.

<h2 id="cap4-4-11">4.11 Síntesis del capítulo</h2>

El diseño experimental de esta tesis organiza los experimentos en cinco benchmarks. B2 mide el efecto del preprocesamiento de ComfyUI sobre el caso de referencia. B1 compara las tres técnicas de reconstrucción sobre ese mismo caso, caracterizando en qué es buena cada una según el criterio de uso (documentación con potencial de integración BIM, síntesis de vistas, renderizado en tiempo real). B3 generaliza esa comparación a los tres casos de estudio definidos en el Capítulo 3, evaluando qué técnica es más compatible con cada nivel de complejidad geométrica y ornamental. B4 contrasta si un dataset combinado de drone y cámara mejora la cobertura de captura sin degradar la calidad de reconstrucción. B5 valida, mediante un checklist cualitativo, la compatibilidad de los outputs con visores web y la reproducibilidad del pipeline completo a partir de su documentación. El toolchain de reconstrucción —Nerfstudio, COLMAP o RealityScan para SfM y SuperSplat para la edición de splats de 3DGS— es el mismo en los cinco benchmarks, sin comparación entre alternativas. Google Colab se incorpora como entorno de análisis y comparación de resultados, sin intervenir en el entrenamiento de los modelos. Las cinco hipótesis de trabajo (H1–H5) se operacionalizan con métricas cuantitativas y análisis cualitativo (H1–H4) o de checklist cualitativo (H5).

Las métricas de evaluación y criterios de análisis —PSNR, SSIM, tiempo de procesamiento, peso del archivo, tasa de fallos, tasa de registro SfM y el análisis cualitativo de fidelidad geométrica— cubren las dimensiones de calidad visual, fidelidad geométrica, eficiencia computacional, viabilidad de distribución en repositorios digitales patrimoniales, robustez ante la complejidad del objeto relevado y viabilidad práctica de un dataset multi-dispositivo.

Los resultados de los experimentos aquí diseñados se presentan y analizan en el Capítulo 5.

*— Continúa en Capítulo 5: Análisis de resultados —*
