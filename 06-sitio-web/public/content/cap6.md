Este capítulo tiene como objetivo no solo documentar el conocimiento que se ganó a partir de la búsqueda de validación de las hipótesis en el capítulo anterior, sino también definir, a partir de estas conclusiones, cuál es el pipeline definitivo de reconstrucción en 3D recomendado para asegurar dos fines:

- La integración con HBIM

- La construcción de un archivo digital web

En la búsqueda por garantizar este doble objetivo se genera una nueva propuesta que tiene el fin de asegurar mayor inteligencia en la interpretación de los datos al momento de realizar la integración: Se trata de la propuesta de un paso adicional dentro del flujo de trabajo que no había sido previsto al momento de diseñar la experimentación. La oportunidad de sumar una herramienta propia de segmentación dentro del pipeline que garantice una lectura más clara de la arquitectura que brinda la nube de puntos densa y permita introducirnos en un flujo de reconstrucción con BIM de forma más rápida y asertiva. 

Lo que vamos a repasar durante este capítulo es la evidencia empírica que ganamos para fundamentar esta recomendación y vamos a cruzar esta información con material académico que nos permita validar o contradecir algunas de las premisas que afirmamos en el capítulo previo. Podría afirmarse que este capítulo es una de las piezas claves de esta investigación porque pretende dar respuesta a la principal pregunta que plantea esta tesis: ¿Puede una técnica de reconstrucción de computer vision agilizar un trabajo de digitalización de obras construidas y colaborar en la construcción de un archivo digital? 

<h2 id="cap6-6-1">6.1 Criterios de selección de técnica según el objeto patrimonial</h2>

El hallazgo central del Capítulo 5 es que **no existe una técnica óptima en términos absolutos** (H1, parcialmente confirmada), pero identificamos potencialidad y desventajas en cada una de ellas para entender cómo estas técnicas pueden ser más o menos óptimas para nuestro objetivo. Esta evidencia está plasmada en la Tabla 6.1. De las tres técnicas evaluadas, solo dos —SfM y 3DGS— entran en los pipelines definitivos de este capítulo; Nerfacto queda explícitamente excluida, por las razones que documentamos. 

| Técnica                 | Rol en los pipelines definitivos                                                                                                                                                      | Evidencia (Capítulo 5)                                                                                                                                                                                                                                                           |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **SfM (Fotogrametría)** | Registro de cámaras y geometría de partida para Splatfacto. Output de nube de puntos para pipeline de segmentación para integración HBIM y mesh texturizada como respaldo documental. | Es la única técnica necesaria para correr otros procesos como 3DGS. Su output de nube de puntos tiene una integración óptima para flujos HBIM. Define geometría explícita a través de su mesh (sección 5.2.3).                                                                   |
| **Splatfacto (3DGS)**   | Procesamiento protagonista para el pipeline de construcción de archivo digital web. (sección 6.2.3)                                                                                   | Superó a Nerfacto en PSNR/SSIM en los tres casos de estudio (Tabla 5.7); mejor compatibilidad de publicación web entre las tres técnicas (sección 5.6); archivo liviano (Tabla 5.17)                                                                                             |
| **Nerfacto (NeRF)**     | **Excluida de ambos pipelines definitivos**                                                                                                                                           | No ofrece una ventaja decisiva en ningún criterio de uso evaluado en esta tesis: peor que Splatfacto en fidelidad de render en los tres casos (Tabla 5.7); sin ruta de publicación web estándar (sección 5.6); no produce geometría explícita utilizable para BIM (sección 6.3). |

*Tabla 6.1 — Rol de cada técnica en los pipelines definitivos propuestos, y evidencia que respalda la exclusión de Nerfacto.*

Que NeRF es la técnica menos compatible con nuestro objetivo es algo que algunos investigadores ya venían relevando en el material que consultamos para entender el estado del arte: [Rangelov et al. (2026)](#ref-rangelov-2026), en una comparación directa entre NeRF y 3DGS sobre entornos interiores y exteriores, encuentran el mismo patrón —3DGS supera a NeRF en eficiencia computacional y reducción de ruido—. 

Hay excepciones puntuales que descubrieron otros investigaciones, sobre el potencial de NeRF cuando el dataset de entrada es pobre, aparentemente esta técnica tiene mayor poder de reconstrucción con registros escasos. [Croce et al. (2024)](#ref-croce-2024) es uno de los autores que valida esta afirmación demostrando cómo algunos resultados de NeRF superan procesamientos de fotogrametría si el dataset tiene pocas imágenes o estas tienen baja resolución. Como parte de nuestra recomendación del pipeline es la creación de un registro completo que reconstruya de forma completa la obra brindando recorridos en 360 completos en al menos tres niveles de altura, podríamos afirmar que la problemática de un dataset incompleto puede ser descartada dentro del flujo de trabajo que recomendamos. 

Se puede afirmar que la técnica de NeRF tiene mucha potencialidad para la resolución de otros casos de uso, posiblemente vinculados a la reconstrucción de escenarios para eventos cinematográficos o generación de material audiovisual (teniendo en cuenta la potencialidad de la técnica para generar nuevos paths de cámara y renderizar videos nuevos). La siguiente animación es un ejemplo de esto, la prueba que se hizo en este caso fue la construcción de un path de cámaras nuevo utilizando el visor de Nerfstudio y renderizando nuevamente en base a la reconstrucción de NeRF. Si bien la calidad visual del cielo tiene defectos, se logró reconstruir puntos de vista únicos de la escena. Este experimento dio cuenta del potencial de NeRF para generar resultados visuales únicos que pueden ser de utilidad para producciones de imagen y sonido. Si bien el potencial es claro, se trata de un caso de uso que se aleja bastante del objetivo de nuestra investigación. 

![Render de Nerfacto sobre Los Paraguas con un recorrido de cámara personalizado, distinto al del video de captura original](/content/assets/cap6-paraguas-nerf-custompath.gif)

*Figura 6.1 — Los Paraguas, Nerfacto: recorrido de cámara nuevo, generado con el visor de Nerfstudio, no presente en el video de captura original. Fuente: `nerf-custompath.mp4`.*

Un aspecto importante para destacar de la Tabla 6.1 es la incidencia de un buen registro de imágenes. El éxito tanto de SfM como de 3DGS depende de la calidad del registro y qué tan completo es el recorrido que plantea el dataset. El pipeline que proponemos incorpora esta aclaración para garantizar el éxito del flujo de trabajo (sección 6.2.1). 

<h2 id="cap6-6-2">6.2 Pipeline definitivo: de la captura a BIM y al archivo digital web</h2>

A continuación vamos a especificar las características del pipeline recomendado para llevar de punta a punta un proceso de reconstrucción 3D que permita integración con BIM y subida a un archivo digital. 

El pipeline parte de la captura, donde se recomienda un único dispositivo (ya sea DJI Neo 2, o Insta360, priorizando el primero si la obra a capturar tiene altura y hay que registrar cubiertas). El proceso de captura incluye una recomendación importante: cuanto más completo sea el dataset y el recorrido que se plantee en el video mejor va a ser la reconstrucción y la interpretación de la geometría en el procesamiento. Luego de la captura se genera el proceso de SfM donde recomendamos en concreto dos herramientas: COLMAP a través de Nerfstudio o RealityScan. La primera herramienta es idónea si el usuario busca realizar los entrenamientos con un único software, y la ventaja principal de RealityScan es que, si bien es una herramienta con limitaciones en la configuración de la corrida de SfM, su tiempo de procesamiento es mucho más rápido y sus resultados son óptimos. Como resultado de este proceso el pipeline genera dos componentes: una nube de puntos densa que representa la geometría de la escena y un archivo en formato malla texturizada que contiene la geometría sólida de la escena. En este punto es donde en el pipeline se genera una bifurcación que habilita dos escenarios:

a) Bifurcación 1: Integración con BIM a partir de una segmentación de la nube de puntos densa

b) Bifurcación 2: Generación de un .splat utilizando Gaussian Splatting para la subida de la escena digital a la web del archivo. 

En la primera bifurcación se propone un sub pipeline donde cobra protagonismo un paso adicional propuesto por este proyecto de investigación: la segmentación a partir de un algoritmo que interpreta la geometría de la nube de puntos y permite categorizar y subdividir sus componentes por el objeto arquitectónico: cubierta, mampostería, suelo, etc. Este paso adicional es una propuesta de esta tesis que tiene como objetivo reducir tiempos y optimizar la interpretación del modelo de cara a un proceso de reconstrucción en BIM. La sección 6.2.2 elabora con mayor profundidad esta propuesta. 

La segunda bifurcación tiene como objetivo generar un archivo .splat que va a utilizarse para mostrar la geometría del edificio en navegadores webs. El objetivo de este sub pipeline es aprovechar las bondades de la técnica de Gaussian Splatting para reconstruir con precisión geométrica escenas de gran complejidad, y permitir a los usuarios la descarga del .splat del edificio con el fin de comprender y entender la obra. 

Una de las principales conclusiones de la H1 es entender qué técnica es mejor para la reconstrucción 3D y cuáles pueden aportar dentro de nuestro objeto de estudio, y podemos afirmar que tanto 3DGS como SfM aparecen como etapas complementarias de un mismo flujo de trabajo, algo con lo que algunos autores ya venían explorando como [Lyu et al. (2025)](#ref-lyu-2025) que plantea en el texto "3DGSR: Implicit Surface Reconstruction with 3D Gaussian Splatting" la posibilidad de generar un híbrido entre 3DGS y NeRF. 

La Tabla 6.1 permite visualizar de forma gráfica la propuesta y los pasos del pipeline completo de reconstrucción. 

![Diagrama del pipeline definitivo: tronco común de captura y SfM que se bifurca en una rama HBIM (segmentación, control de calidad humano, nube segmentada — implementado; importación a Revit, modelado paramétrico, vínculo documental — conceptual) y una rama de archivo digital web (Splatfacto, SuperSplat, exportación), que convergen en la descarga dual del archivo digital web. A la derecha del tronco común, un recuadro conceptual señala la prueba de concepto de reconstrucción geométrica asistida por IA (sección 6.3.4), explorada como alternativa a la malla texturizada](/content/assets/cap6-pipeline-definitivo.png)

*Figura 6.2 — Pipeline definitivo: tronco común, rama HBIM y rama archivo digital web. Fuente: [`build_pipeline_diagram.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_pipeline_diagram.py#scripts).*

<h3 id="cap6-6-2-1">6.2.1 Comienzo del pipeline con SfM y aprendizajes</h3>

Esta sección propone profundizar en aquellos aspectos aprendidos durante los experimentos que proponen validar las distintas hipótesis, y comprender cuánto de aquello sirvió para establecer hoy por hoy un criterio en común que nos permita definir cuál es el flujo de trabajo que se recomienda. 

La captura con un único dispositivo es una decisión que se apoya en los resultados del Capítulo 5 (secciones 5.5.2–5.5.6). Los pipelines definitivos de esta tesis, en consecuencia, **no combinan dispositivos de captura** dentro de un mismo dataset; DJI Neo 2 e Insta360 X5 son alternativas válidas usadas en solitario (Capítulo 3, secciones 3.6.1 y 3.6.3), no complementos entre sí. Esta recomendación tiene que ver con que no pudo demostrarse que la combinación de dispositivos mejorara la reconstrucción, y por el contrario, la combinación suma costos de cómputo y mayor tiempo de ejecución. Se prioriza así un pipeline que funcione y que a la vez sea simple. 

Otro aspecto importante que validamos tiene que ver con la posibilidad de someter al dataset a un preprocesamiento de imágenes. Los pipelines de limpieza que generamos utilizando ComfyUI dieron cuenta de que ambas variantes de investigación (por un lado la eliminación de distracciones y por otro la eliminación del contexto) no generan aportes significativos en la reconstrucción que puedan justificar su costo y su demora. Esta conclusión fue determinante para definir que **el pipeline final no necesita un paso adicional de procesamiento** sino que el dataset original es suficiente para lograr buenos resultados. Si analizamos en profundidad la evidencia que sobre este tema en materia de investigación parece sostener que otros investigadores han llegado a conclusiones parecidas: [Lu et al. (2026)](#ref-lu-2026) construyeron el benchmark más grande hasta la fecha para reconstrucción "distractor-free" (DF3DV-1K, más de mil escenas) y encontraron que incluso los métodos especializados en este problema —más sofisticados que la combinación de detección e *inpainting* usada en esta tesis— logran solo mejoras modestas (+0,96 dB PSNR) sobre un dataset curado específicamente para evaluarlos. 

Un hallazgo de esta investigación **en relación al procesamiento de SfM es la importancia de la verificación binaria**. Se recomienda sumar un paso estándar de verificación binaria al momento de validar la tasa de registro reportada por el wrapper de conversión (que en Nerfstudio suele ser ns-process-data). En nuestro caso exploramos tanto el uso de RealityScan como el de Nerfstudio para la generación de COLMAP, ambas herramientas nos permitieron generar procesos de SfM exitosos, en algunos casos, se recomienda probar ambas y elegir el mejor resultado para avanzar con el pipeline (Capítulo 4, sección 4.4.3). El registro binario recomendado como paso adicional permite identificar si el registro reportado es bajo y si hay componentes desconectados en la reconstrucción (un dataset híbrido puede generar componentes dispersos en COLMAP, o incluso reportar fallos en casos en los cuales el modelo puede estar completo, como ocurrió con el Templete Central). 

<h3 id="cap6-6-2-2">6.2.2 Integración con HBIM</h3>

Para garantizar la integración con sistemas BIM el pipeline propone utilizar la nube de puntos densa como referencia de la geometría general del edificio, y utilizar la malla texturizada como una pieza adicional que simplemente permite constatar como resultado documental. Teniendo en cuenta la parametrización de componentes que caracteriza a la metodología BIM **se propone una segmentación de la nube de puntos** con el fin de mejorar la interpretación general del modelo y brindarle a programas como Revit o Archicad un archivo de nube integrado que ya cuente con el desglose y la identificación de sus componentes principales a nivel arquitectónico. La segmentación propuesta abarca componentes como cubierta, columnas, paredes o barandas, y piso. Con el fin de realizar esta segmentación se utilizó el siguiente [`poc_segmentation_multi_site.py`](https://thesis-3d-reconstruction.vercel.app/?script=poc_segmentation_multi_site.py#scripts).

Además de la segmentación se propone el uso de un editor online que le permita a los usuarios manipular la nube de puntos generada y poder eliminar puntos del entorno si lo consideran necesario. Este mismo visor permite la posibilidad de exportar en formato .ply la nube segmentada y editada. Tanto este archivo .ply como el .splat que se genere con el procesamiento de Splatfacto van a ser los dos archivos que van a acompañar la publicación de las obras en el archivo digital. 

Como alternativa exploratoria a la malla texturizada como punto de partida geométrico, la sección 6.3.4 documenta una prueba de concepto de reconstrucción asistida por un agente de IA con control directo sobre un software de modelado 3D. 

Hay una parte del flujo de HBIM que queda por fuera del alcance de esta tesis y tiene que ver con la integración de este archivo .ply dentro de un entorno de trabajo (como por ejemplo en Revit), y cómo la importación de este archivo como referencia de scan-to-BIM puede convertirse en parte del proceso de modelado y parametrización del edificio. Este proyecto de investigación propone de forma conceptual esta integración y disponibiliza los archivos segmentados y editados, pero no implementa la solución ya que es parte de un flujo de trabajo que escapa del fin de esta tesis. El pipeline propone documentar también y conservar la malla texturizada producto de SfM para acompañar cualquier referencia adicional del modelo que un proceso de BIM necesite con el fin de entender la complejidad de la obra. 

<h3 id="cap6-6-2-3">6.2.3 Rama hacia el archivo digital web</h3>

La otra rama del pipeline propone utilizar entrenamiento de Gaussian Splatting para generar un archivo de gaussianas que permita representar la escena para visualizarse en cualquier navegador web utilizando Play Canvas como dependencia para el visualizador. Una vez obtenido el archivo en formato .ply/.splat se invita a la utilización de SuperSplat para la edición manual del mismo, esta herramienta open source permite editar gaussianas de escenas de gran complejidad y borrar primitivas con el fin de limpiar la escena y hacer foco en la obra de arquitectura. La publicación en el archivo digital propone publicar tanto el archivo segmentado para HBIM como el archivo .splat con la escena. En el siguiente enlace se puede visualizar una muestra del archivo digital propuesto: [Archivo digital](https://thesis-3d-reconstruction.vercel.app/archivo-digital). 

<h2 id="cap6-6-3">6.3 Detalle de implementación: segmentación semántica de la nube de puntos</h2>

<h3 id="cap6-6-3-1">6.3.1 Propuesta y antecedentes en la literatura</h3>

Como mencionamos con anterioridad, una de las propuestas de esta tesis es sumar una capa de segmentación al resultado de SfM para poder enriquecer el proceso de BIM. Esta segmentación semántica contó con dos exploraciones: por un lado la segmentación con un script y por otro la exploración de una capa adicional de inteligencia utilizando un VLM como modelo interpretativo de la geometría. Durante esta sección se desarrolla en profundidad los resultados de las dos exploraciones. 

Ese paso de conversión no es del todo nuevo en la literatura: [Lyu et al. (2025)](#ref-lyu-2025) propone implementar una capa división semántica de gaussianas utilizando distancia con signo (SDF) dentro de las propias gaussianas para extraer superficies explícitas de un modelo 3DGS entrenado. Lo interesante de esta propuesta es que, si bien es una línea de investigación activa y no un terreno sobre el que haya certezas, la evolución en modos de segmentación de escenas gaussianas puede derivar en la construcción de una ruta directa de Splatfacto a BIM en el futuro.

<h3 id="cap6-6-3-2">6.3.2 Implementación: segmentación semántica de la nube de puntos</h3>

Con el fin de profundizar acerca de la propuesta de segmentación para la nube de puntos densa de SfM es importante entender el estado del arte que nos llevó a plantear la integración con HBIM y el proceso de BIM como un flujo de trabajo posible de mejorar: recorrer la nube completa e identificar a mano qué región corresponde a cada elemento constructivo (cubierta, columna, muro, piso) antes de empezar a levantar geometría paramétrica es un proceso tedioso y artesanal en su ejecución. Este cuello de botella está documentado en la literatura de *scan-to-BIM* para patrimonio —[Romero-Jarén y Arranz (2021)](#ref-romero-jaren-2021) lo describen como el paso "muy costoso en tiempo y enteramente delegado al trabajo manual de expertos, lejos de estar automatizado". Este descubrimiento motivó una prueba de concepto adicional dentro de esta tesis: un clasificador geométrico que segmenta automáticamente la nube densa de SfM en las cuatro clases relevantes para BIM antes de exportarla como referencia.

El script [`poc_segmentation_multi_site.py`](https://thesis-3d-reconstruction.vercel.app/?script=poc_segmentation_multi_site.py#scripts) implementa esta clasificación sin redes neuronales ni datos de entrenamiento, apoyándose únicamente en propiedades geométricas locales de la nube:

1. **Nivelado**: El primer paso consiste en la nivelacion porque los procesos de generacion de nube de puntos a traves del uso de COLMAP y RealityScan no siempre posicionan el edificio en los ejes de forma correcta, siendo correcto un posicionamiento de elevacion sobre el eje Z donde el plano del eje X e Y contiene la base del edificio. Este paso lo que realiza es un ajuste del plano de piso por RANSAC y rotación de la nube para que quede horizontal. 
2. **Verticalidad**: A partir de ese paso lo que se puede distinguir es elevaciones o superficies verticales de superficies horizontales. Se realiza haciendo una estimación de normales para distinguir superficie como pisos y techos y diferenciarla de planos como paredes o columnas. 
3. **Bandas de altura**: Con la identificacion de banda de altura lo que hacemos es distinguir donde finaliza la densidad de la nube de puntos para comprender donde se encuentra su cubierta. A partir de un histograma de alturas se puede identificar la finalizacion de la volumetria sin tener que asumir una altura especifica, que naturalmente puede ir variando en distintos edificios. 
4. **Columna vs. elemento no estructural**: De los componentes en elevacion identificados en los pasos previos ahora es importante identificar cuales se corresponden con columnas y cuales son paredes o manposteria no estructural. Para este punto el script lo que hace es dividir la planta del edificio en una grilla y luego evalua hasta que punto de la cubierta llega el componente, si el mismo se conecta con la losa superior es porque se trata de un elemento estructural. Este paso separa columnas de barandas en la mayoría de los casos, aunque cada fragmento hereda la etiqueta de su celda de planta: los fragmentos que mezclan elementos o quedan cerca del umbral son identificados como inconclusos y requieren revisión manual (sección 6.3.3).

La Tabla 6.2 resume el resultado sobre los tres casos de estudio y representa los resultados de la segmentación y cómo se generaron distintos grupos de categorías alineadas con los parámetros BIM. Por otro lado las Figuras 6.3 a 6.5 muestran la clasificación resultante en el [visor web de segmentación](https://thesis-3d-reconstruction.vercel.app/segmentador). 

| Caso de estudio             | Puntos totales | Cubierta | Columna | Baranda/pared no estructural | Piso/base |
| --------------------------- | -------------- | -------- | ------- | ---------------------------- | --------- |
| Templete Central            | 589.605        | 150.000  | 19.094  | 33.651                       | 386.860   |
| Los Paraguas                | 502.817        | 196.453  | 127.293 | 6.044                        | 173.027   |
| Panteón Asociación Catalana | 356.234        | 39.346   | 48.555  | 96.249                       | 172.084   |

*Tabla 6.2 — Conteo de puntos por clase resultante de la segmentación automática, tres casos de estudio.*

![Templete Central segmentado en el visor web: techo (rojo), columnas (verde), baranda no estructural (amarillo) y piso (azul)](/content/assets/cap6-segmentacion-templete.png)

*Figura 6.3 — Templete Central: las cuatro clases mapean directamente a categorías de Revit (Roofs, Structural Columns, Railings, Floors).*

![Los Paraguas segmentado: ambas cubiertas tipo hongo, vástago central y piso correctamente diferenciados](/content/assets/cap6-segmentacion-paraguas.png)

*Figura 6.4 — Los Paraguas: la doble curvatura de las cubiertas se resuelve correctamente pese a no ser una geometría plana.*

![Panteón Asociación Catalana segmentado, con la arboleda circundante excluida de la clasificación](/content/assets/cap6-segmentacion-panteon.png)

*Figura 6.5 — Panteón Asociación Catalana: el filtrado por color (índice ExG) excluye la vegetación circundante antes de clasificar, evitando que contamine las clases estructurales.*

**Visor de segmentación y herramientas de edición** 

Lo que se puede identificar a partir de la Figura 6.5 demuestra que, si el edificio tiene un contexto cercano de vegetación, estos puntos son interpretados dentro de la segmentación como partes de la arquitectura. Queda en evidencia la necesidad de incluir un modo de edición manual para poder continuar optimizando la nube de puntos, con ese fin se incluye en el visor la posibilidad de eliminar puntos y guardar el modelo (Figura 6.6). Esta solución está fundada por la literatura: [Croce et al. (2023)](#ref-croce-2023) y [Pan et al. (2024)](#ref-pan-2024) framean sus propuestas como *"semi-automáticas"* precisamente porque ningún clasificador —ni el geométrico simple de esta tesis, ni los basados en aprendizaje profundo— elimina la necesidad de una revisión humana antes de que el resultado se use como base de un modelo BIM.

![Modo de selección manual activo sobre Templete Central, con un rectángulo de selección arrastrado sobre parte de la cubierta](/content/assets/cap6-segmentacion-edicion-manual.png)

*Figura 6.6 — Editor manual del visor: control de calidad humano sobre la clasificación automática antes de exportar por clase.*

<h3 id="cap6-6-3-3">6.3.3 Exploración: segmentación asistida por modelos de visión</h3>

Teniendo en cuenta que la segmentación a través del script puede contener errores debido a que respeta criterios muy concretos de geometría y en algunos casos las obras arquitectónicas pueden ser mucho más complejas que lo que suponen estas simples reglas, la tesis propone indagar también sobre el uso de modelos de visión con el fin de descubrir si estos modelos son capaces de realizar una segmentación de mayor calidad que la automatización que provee el script. Lo que vamos a medir es la capacidad de los modelos de visión de reconocer las mismas categorías que identifica el script de segmentación geométrica. Una aclaración importante a realizar es que actualmente las categorías BIM incluyen otras familias, como vegetación y mobiliario. Con el fin de mantener una comparación justa entre el script de segmentación y los modelos de visión, y teniendo en cuenta que el script de segmentación no puede distinguir vegetación y mobiliario, vamos a comparar los resultados sólo en aquellas categorías que tanto el script como los modelos podrían identificar, así los parámetros de comparación son justos. 

*Categorías y referencia.*: Las categorías definidas para el etiquetado coinciden con las que utiliza Revit: columna, muro, baranda, cubierta, piso, escalera, rampa, abertura, mobiliario, vegetación y otro. Se definieron estas categorías porque Revit es el software BIM que lidera el mercado y que marca el estándar sobre este tipo de categorizaciones. Hay una diferencia sustancial entre las categorías del etiquetado, y las que efectivamente luego se utilizaron en la comparación. Como indicamos con antelación tanto vegetación como mobiliario no podían ser segmentados por el script entonces quedaron afuera de la comparación, sin embargo como son familias legítimas dentro del universo de categorización de BIM se utilizaron para el etiquetado con el fin de que la cobertura de categorías sea completa y represente el estándar de la industria. 
Para comparar el nivel de exactitud de los modelos de visión hubo que crear un test a ciegas donde fui definiendo de forma manual un relevamiento visual de los elementos de la obra, creando un etiquetado que nos permite utilizar como punto de partida para comprender en el futuro si las etiquetas identificadas por el modelo coinciden con las propias. Las pruebas se hicieron en los tres edificios, y se definió una muestra por clase geométrica de 102 regiones (Templete 35, Los Paraguas 27 y Panteón 40). La única condición necesaria para evaluar los tres edificios era contar con la nube de puntos y contar con la referencia del path de las imágenes que genera el COLMAP cuando calcula las posiciones de cámara y su recorrido. 
Cada región se etiquetó a ciegas, sin ver la clase geométrica ni la respuesta de ningún modelo, a partir de hasta tres recortes de las fotografías del relevamiento con la región marcada y una planta de ubicación. Treinta regiones se repitieron mezcladas, sin aviso, para medir mi propia consistencia al etiquetar (acuerdo intraevaluador): coincidieron 26 de 30 (kappa de Cohen 0,84). Esa medida no dice si otra persona etiquetaría igual. Para contrastarlo, una segunda persona, sin formación en arquitectura, etiquetó 30 regiones, diez por edificio elegidas por sorteo, con la misma hoja y las mismas categorías, sin ver mis etiquetas ni las respuestas de los métodos. Antes de empezar revisó la lista de categorías y no tuvo dudas sobre su significado. Coincidimos en 26 de 30 (kappa de Cohen 0,83, acuerdo entre evaluadoras). La referencia quedó con ocho categorías presentes: cubierta 23, piso 20, vegetación 19, mobiliario 12, muro 10, columna 9, baranda / parapeto 8 y otro 1. Las cuatro categorías que son comunes al script y a los modelos de visión son: cubierta, piso, columna y muro o pared no estructural, evaluamos el total de regiones pero hacemos una separación entre las 70 regiones que contienen estas cuatro categorías, y las 32 regiones que contienen categorías que el script no identifica. 

*Métodos.* Se compararon cuatro métodos frente a esa referencia:

- **Regla geométrica**, la de la sección 6.3.2, traducida a las mismas categorías (cubierta, piso, columna y muro o pared no estructural). Por construcción, no puede nombrar mobiliario ni vegetación ni otro, por lo tanto su valor de F1 es cero. El script separa lo vertical en altura y aquellos elementos que llegan a cubierta son identificados como estructurales mientras que los otros son reconocidos como envolventes no estructurales por lo tanto son identificados como barandas o como paredes no estructurales, para este experimento en particular pared no estructural y muro se fusionan en una misma clase. 
- **Modelo de visión chico**: Qwen3-VL-2B ([Bai et al., 2025](#ref-bai-2025)), un modelo abierto de 2.000 millones de parámetros, por su tamaño el modelo podría correrse en una GPU de 6 GB como la que plantea el hardware de esta tesis. 
- **Modelos de visión de gran escala**: Claude Sonnet 5.5 ([Anthropic, 2026](#ref-anthropic-2026)) y Gemini 3.5 Flash ([Google DeepMind, 2026](#ref-google-2026)), consultados por API, con hasta tres vistas por región; la clase resultante definida es la que desempata dentro de las etiquetas que se le asignan a las tres vistas. Por las características y el peso de estos modelos no podrían correrse de forma local, por lo tanto lo que propone el pipeline en este paso es correrlos en un servicio externo y pagar un costo por la consulta. Para este experimento se utilizó como servicio externo la nube de ComfyUI. 
- **Segmentación por texto proyectada a la nube**: Se utilizó SAM3 ([Carion et al., 2025](#ref-carion-2025)) es un modelo de Meta que permite no solo realizar detección de objetos sino además realiza lo que se denomina *Promptable Concept Segmentation*: a partir de una serie de indicaciones el modelo identifica en una imagen los componentes o elementos que se han definido con anterioridad, la identificación puede ser definida por un prompt que puede ser tan simple como 'pared' y tan específico como 'pared de ladrillo con indicaciones de deterioro'. Para este experimento en concreto las marcas que se definieron fueron las siguientes: «column», «wall», «roof», «floor», «tree», etc. Corre en el equipo del pipeline (una GPU de 6 GB, unos 3 segundos por foto), sin costo por consulta y sin sacar fotografías del equipo. Se segmentaron 137 fotos del Templete, 141 de Los Paraguas y 146 del Panteón; el umbral de confianza y el mínimo de votos por punto se eligieron en un sitio y se aplicaron al otro, en los dos sentidos.

Los modelos de visión que responden preguntas recibieron dos: una cerrada, que da la lista de categorías, y una abierta («¿qué hay dentro del recuadro rojo?»), leída con un diccionario fijo. Se excluyeron las vistas en que se veían personas, por lo que los modelos que miran recortes evalúan 100 de las 102 regiones. El modelo chico evalúa 80 regiones: 60 de los dos primeros y 20 del Panteón.

![Seis regiones de la muestra con su recorte de foto y la clase asignada por la autora, la regla geométrica, Gemini, Claude y SAM3](/content/assets/cap6-vlm-mc-ejemplos.png)

*Figura 6.7 — Un ejemplo de seis regiones utilizadas para la clasificación y la clase que se le fue asignada a cada componente identificado en la imagen. La columna del ejemplo fue reconocida por todos los métodos. El césped fue catalogado como vegetación que es una etiqueta correcta, se identificó también la naturaleza de la baranda que es parte del equipamiento público. Gemini pudo identificar con éxito los muros del panteón y su cubierta, incluso teniendo una arquitectura ornamental de gran complejidad que no separa de forma limpia la geometría de sus partes como sí lo hace el Templete por su naturaleza moderna.*

![Tres fotografías del relevamiento y las máscaras de SAM3 coloreadas por categoría](/content/assets/cap6-vlm-mc-sam3-mapas.png)

*Figura 6.8 — La imagen ilustra la segmentación por texto a partir de imágenes utilizando el modelo SAM3 con confianza de 0,7 o más. En la izquierda las imágenes utilizadas como referencia del dataset y a la derecha las máscaras realizadas por el modelo con el fin de identificar las categorías especificadas con anticipación. Un aspecto interesante del análisis de SAM3 es que la cubierta desde un punto de vista peatonal no la identificó como tal, pero lo hizo en imágenes aéreas, un factor que permite también entender la importancia de una captura y registro completo de la obra desde distintas alturas para darle a los modelos mayor contexto de las mismas. El modelo SAM3 tuvo dificultades para distinguir la diferencia entre columnas y muros en El Panteón, una confusión entendible considerando que en este tipo de obras los componentes estructurales son parte también de su envolvente y distinguirlos es asumir que las columnas son estructurales y no solo una parte ornamental de las fachadas.*

*Resultados.* 

En términos generales en el aporte de los modelos de visión da más precisión y complementa el trabajo que ya realiza el script. Donde el script saca 0,68 Gemini saca 0,85 y Claude 0,83, SAM3 queda a la par con 0,71 (Tabla 6.6). Los modelos de visión son superiores principalmente en dos cuestiones (Tabla 6.3): 

- Identificar lo que es estructural de lo no estructural: para este apartado es clave entender que el script no distingue un muro portante estructural de una envolvente porque identifica a la masa de forma vertical y le asigna la categoría de columna. En cambio los modelos de visión tienen mayor capacidad para reconocer elementos estructurales. 

- Los modelos suman la capacidad de identificar categorías que el script actualmente no está identificando: como vegetación, mobiliario, y otros. 

| Pregunta                                                               | Script   | SAM3     | Claude   | Gemini   |
| ---------------------------------------------------------------------- | -------- | -------- | -------- | -------- |
| De las 70 regiones estructurales, ¿cuántas reconoce?                   | 60       | 51       | 53       | 53       |
| Cuando dice «cubierta», ¿cuántas veces lo es?                          | 23 de 30 | 20 de 20 | 18 de 18 | 16 de 16 |
| Cuando dice «piso», ¿cuántas veces lo es?                              | 19 de 29 | 14 de 17 | 16 de 17 | 16 de 16 |
| Cuando dice «columna», ¿cuántas veces lo es?                           | 8 de 20  | 9 de 20  | 9 de 10  | 9 de 10  |
| Cuando dice «muro o pared no estructural», ¿cuántas veces lo es?       | 10 de 21 | 8 de 11  | 10 de 14 | 12 de 15 |
| De las 30 regiones de vegetación, mobiliario y otro, ¿cuántas acierta? | 0        | 26       | 24       | 26       |
| Aciertos sobre las 100 regiones                                        | 60       | 77       | 77       | 79       |

*Tabla 6.3 — Aciertos de cada método frente al etiquetado manual, sobre las 100 regiones con vista de los tres edificios. Claude y Gemini, con pregunta cerrada. «Estructurales»: regiones etiquetadas como cubierta, piso, columna, muro o baranda / parapeto. Muro y baranda / parapeto se cuentan como una sola categoría, porque el script las agrupa.*

Antes de comenzar con el análisis comparativo es importante distinguir las métricas que se utilizaron. Para comparar cada método con el etiquetado manual se usa el F1, una medida que se calcula por categoría y va de 0 a 1. Combina dos preguntas: de todas las regiones que el método etiquetó como, por ejemplo, «columna», cuántas lo eran realmente (precisión); y de todas las columnas que había, cuántas encontró (exhaustividad o *recall*). El F1 solo es alto si las dos respuestas son buenas: un método que llama «columna» a todo encuentra todas las columnas, pero se equivoca casi siempre, y su F1 es bajo. El valor es una nota entre 0 y 1 y se calcula de dos maneras: con todas las categorías y con las cuatro categorías aisladas que identifica el script. 

La comparativa entre modelos tiene una primera diferencia y es la categorización con pregunta abierta y con pregunta cerrada. La pregunta cerrada sería aquella que se hizo con opciones concretas: se le muestra al modelo la imagen y se le da una serie de opciones (que son las categorías de objetos arquitectónicos que se definieron al comienzo), y el modelo elige la opción que considera mejor. Para preguntas cerradas y con todas las categorías los resultados fueron los siguientes: el macro-F1 del script que utiliza la regla geométrica es de 0,31, mientras que Gemini como modelo grande de análisis de visión logra 0,68 y Claude alcanza 0,60. SAM3, que no responde preguntas sino que segmenta las fotos a partir de textos, obtiene 0,51. Con los tres edificios, Gemini con la pregunta cerrada supera a SAM3 con una diferencia que no se explica por el azar (+0,16; IC 95 % +0,07 a +0,26). Esa ventaja sale casi toda del Panteón, donde Gemini llega a 0,70 y SAM3 se queda en 0,37 (Tablas 6.4 y 6.5) en 40 regiones.

Con la pregunta abierta los dos modelos grandes pierden parte de su ventaja, lo que indica que la lista de opciones sí los ayuda: sin ella, describen el elemento con palabras más vagas («paved path», «stone dome») y las vistas de una misma región coinciden menos. Gemini, que era el modelo con mejor score en preguntas cerradas, baja de 0,68 a 0,54, y Claude de 0,60 a 0,55; con la pregunta abierta, ninguno de los dos supera a SAM3. Qwen3-VL-2B, que es el modelo más chico del análisis, da una devolución muy parecida en ambos casos: 0,47 en cerrada y 0,46 en abierta (evaluado con una vista por región, en 80 regiones).

| Método                | Templete (35 regiones) | Los Paraguas (25) | Panteón (40) |
| --------------------- | ---------------------- | ----------------- | ------------ |
| Regla geométrica      | 0,55                   | 0,50              | 0,24         |
| SAM3                  | 0,79                   | 0,68              | 0,37         |
| Gemini, cerrada       | 0,82                   | 0,79              | 0,70         |
| Gemini, abierta       | 0,67                   | 0,71              | 0,47         |
| Claude, cerrada       | 0,74                   | 0,65              | 0,70         |
| Claude, abierta       | 0,70                   | 0,66              | 0,56         |
| Qwen (chico), cerrada | 0,59                   | 0,43              | 0,48*        |
| Qwen (chico), abierta | 0,48                   | 0,23              | 0,59*        |

*Tabla 6.4 — Macro-F1 de cada método en cada edificio, promediando todas las categorías de la referencia, frente al etiquetado manual (más alto es mejor). Entre paréntesis, la cantidad de regiones evaluadas en cada edificio.*

* En el Panteón, Qwen se evaluó en 20 de las 40 regiones, sorteadas por presupuesto; en esas mismas 20, la regla da 0,35 (no 0,24). Qwen se evaluó con una vista por región; Gemini y Claude votan entre hasta tres vistas. Con 20 a 40 regiones por sitio, los intervalos de confianza son anchos (por ejemplo, Gemini cerrada en el Panteón: 0,56–0,96).

| Método                                             | Regiones | Macro-F1 (IC 95 %) | Acierto simple | Diferencia de macro-F1 con la regla (IC 95 %) |
| -------------------------------------------------- | -------- | ------------------ | -------------- | --------------------------------------------- |
| Regla geométrica (sección 6.3.2)                   | 102      | 0,31 (0,27–0,40)   | 54 %           | —                                             |
| VLM chico: Qwen3-VL-2B, pregunta cerrada (1 vista) | 80       | 0,47 (0,37–0,55)   | 50 %           | +0,08 (−0,03 a +0,17)                         |
| VLM chico: Qwen3-VL-2B, pregunta abierta (1 vista) | 80       | 0,46 (0,34–0,57)   | 40 %           | +0,07 (−0,06 a +0,19)                         |
| VLM grande: Gemini 3.5 Flash, pregunta cerrada     | 100      | 0,68 (0,60–0,83)   | 76 %           | +0,36 (+0,28 a +0,48)                         |
| VLM grande: Claude Sonnet 5.5, pregunta cerrada    | 100      | 0,60 (0,53–0,73)   | 73 %           | +0,28 (+0,20 a +0,38)                         |
| VLM grande: Claude Sonnet 5.5, pregunta abierta    | 100      | 0,55 (0,47–0,69)   | 63 %           | +0,23 (+0,14 a +0,34)                         |
| VLM grande: Gemini 3.5 Flash, pregunta abierta     | 100      | 0,54 (0,46–0,67)   | 59 %           | +0,22 (+0,12 a +0,33)                         |
| Segmentación por texto: SAM3 proyectado a la nube  | 102      | 0,51 (0,44–0,64)   | 70 %           | +0,19 (+0,12 a +0,29)                         |
| Regla + SAM3: la regla decide columna y cubierta   | 102      | 0,41 (0,33–0,52)   | 58 %           | +0,09 (+0,02 a +0,17)                         |

*Tabla 6.5 — Macro-F1 de cada método, promediando todas las categorías de la referencia, frente al etiquetado manual, con los tres edificios juntos, con el intervalo de confianza del 95 % y la diferencia con la regla geométrica. Los modelos que miran recortes evalúan 100 regiones (dos de Los Paraguas no tienen vistas sin personas) y el modelo chico 80, con una vista por región.*

| Método                    | Macro-F1 (IC 95 %) | Diferencia con el script (IC 95 %) | Lectura          |
| ------------------------- | ------------------ | ---------------------------------- | ---------------- |
| Script (regla geométrica) | 0,68 (0,58–0,76)   | —                                  |                  |
| Gemini, pregunta cerrada  | 0,85 (0,76–0,91)   | +0,17 (+0,05 a +0,29)              | Supera al script |
| Claude, pregunta cerrada  | 0,83 (0,74–0,90)   | +0,15 (+0,03 a +0,27)              | Supera al script |
| SAM3                      | 0,71 (0,60–0,81)   | +0,04 (−0,07 a +0,14)              | A la par         |
| Claude, pregunta abierta  | 0,71 (0,60–0,81)   | +0,04 (−0,11 a +0,17)              | A la par         |
| Gemini, pregunta abierta  | 0,64 (0,53–0,74)   | −0,03 (−0,18 a +0,11)              | A la par         |

*Tabla 6.6 — Macro-F1 sobre las cuatro categorías que el script también asigna (cubierta, piso, columna y muro o pared no estructural), calculado sobre las 100 regiones con vista. Una etiqueta estructural puesta a una región de vegetación o mobiliario cuenta como error. Intervalo de confianza del 95 % por bootstrap; diferencia emparejada sobre las mismas regiones.*

Mirar cada edificio por separado (Tabla 6.4 y Figura 6.10) permite hacer una comparativa de los resultados: los modelos de gran escala con pregunta cerrada son los únicos que mantienen su rendimiento en los tres casos, con las regiones de cada edificio: 35, 25 y 40. En el Templete y en Los Paraguas, SAM3 queda cerca de Gemini; en el Panteón, en cambio, la regla y SAM3 caen a menos de la mitad, mientras que Gemini y Claude se sostienen. Podemos afirmar que el edificio que presenta la mayor diferencia es el Panteón, porque tanto en el Templete como en Los Paraguas el script rinde de una forma muy similar a los modelos (Tabla 6.7). La arquitectura ornamental del Panteón, donde la estructura y la envolvente no se separan de forma limpia, es justamente el caso en el que la geometría y los textos pensados para una obra moderna dejan de alcanzar.

| Método | Templete (35 regiones) | Los Paraguas (25) | Panteón (40) |
| ------ | ---------------------- | ----------------- | ------------ |
| Script | 0,82                   | 0,83              | 0,48         |
| Gemini | 0,82                   | 0,82              | 0,80         |
| Claude | 0,82                   | 0,65              | 0,79         |
| SAM3   | 0,91                   | 0,67              | 0,31         |

*Tabla 6.7 — Macro-F1 de cada método en cada edificio sobre las cuatro categorías que el script también asigna, con pregunta cerrada. Entre paréntesis, la cantidad de regiones evaluadas en cada edificio. Con 25 a 40 regiones por edificio los márgenes son amplios: en el Panteón, la diferencia de Gemini con el script es +0,32 (−0,01 a +0,54).*

![Macro-F1 con intervalo de confianza de cada método](/content/assets/cap6-vlm-mc-macro-f1.png)

*Figura 6.9 — Macro-F1 de cada método en los tres edificios, con su intervalo de confianza del 95 % (punto: valor; línea: intervalo). La línea vertical marca el valor de la regla geométrica. Promedio sobre todas las categorías de la referencia.*

![Macro-F1 por edificio de la regla geométrica, SAM3, Gemini, Claude y Qwen con la pregunta cerrada](/content/assets/cap6-vlm-mc-por-sitio.png)

*Figura 6.10 — Macro-F1 de cada método en cada edificio, con la pregunta cerrada, promediando todas las categorías de la referencia (Templete 35 regiones, Los Paraguas 25 y Panteón 40). Gemini y Claude se sostienen en los tres casos; SAM3 acompaña a los modelos grandes en el Templete y cae en el Panteón, igual que la regla geométrica. Qwen (línea punteada) se evaluó con una vista por región y, en el Panteón, en 20 de las 40 regiones.*

El detalle por clase (Figuras 6.11 y 6.12) explica de dónde sale la ventaja. La mayor parte viene de las clases que la regla no tiene —mobiliario, vegetación y otro—, que la regla no puede nombrar y que los modelos grandes reconocen con un F1 cercano a 0,9 en mobiliario y vegetación. Pero los modelos también ganan en clases que la regla sí tiene: en columna aciertan casi todas, mientras que la regla toma por columnas carteles colgantes en el Templete y troncos de árboles en el Panteón. La regla solo compite en cubierta y piso, donde la forma alcanza para decidir. El modelo chico no logra separar las clases y su respuesta cambia según el orden de las opciones (en uno de cada cuatro recortes), por lo que no resulta confiable. Combinar la regla con SAM3, dejando que la geometría decida columna y cubierta, empeora el resultado en lugar de mejorarlo.

![F1 por clase de cada método](/content/assets/cap6-vlm-mc-f1-por-clase.png)

*Figura 6.11 — F1 por clase y método frente al etiquetado manual, en los tres edificios (0 a 1, más alto es mejor). Entre paréntesis, cantidad de regiones de cada clase en la referencia.*

![Matrices de confusión de la regla geométrica, Gemini con la pregunta cerrada y SAM3](/content/assets/cap6-vlm-mc-matrices.png)

*Figura 6.12 — Matrices de confusión de la regla geométrica, de Gemini 3.5 Flash con la pregunta cerrada y de SAM3 frente al etiquetado manual, en los tres edificios. En Gemini, «otro / empate» reúne las regiones cuyas vistas no coinciden en una clase; la fila «otro» corresponde a la única región del Panteón etiquetada así.*

Los errores muestran el límite de cada método. El primero es común a todos: la baranda o parapeto. Los modelos llaman «muro» a lo que etiqueté como parapeto, porque el borde bajo de mampostería del Templete, en la foto, se ve como un muro; la diferencia entre las dos categorías es más de uso que de aspecto, y ningún método la resuelve sin información de altura. El segundo es propio de SAM3 y es el que más pesa: el método depende de que los textos describan bien la arquitectura del edificio. En Los Paraguas, las baldosas rodeadas de césped salen como vegetación, porque el voto por puntos suma el pasto que las rodea; en el Panteón, los pilares y la cúpula salen como columnas (Figuras 6.8 y 6.13). Los parámetros de SAM3 se eligieron entre el Templete y Los Paraguas y se aplicaron sin cambios al Panteón: el resultado muestra que no se trasladan a otra tipología sin revisar los textos. La regla falla todavía más en el Panteón, donde confunde árboles con columnas y cubiertas, porque su criterio supone la geometría limpia de una obra moderna.

![Planta de las regiones de la muestra coloreadas por clase según la autora, la regla geométrica y SAM3](/content/assets/cap6-vlm-mc-nube-clases.png)

*Figura 6.13 — Planta de las regiones de la muestra sobre la nube (en gris), coloreadas por la clase de la referencia (izquierda), la regla geométrica (centro) y SAM3 (derecha). Los círculos marcan las regiones en desacuerdo con la referencia. Arriba, el Templete Central: los parapetos del perímetro, que la regla acierta y SAM3 llama muro. En el medio, Los Paraguas: el mobiliario y la vegetación que la regla agrupa como piso, y las baldosas junto al césped que SAM3 llama vegetación. Abajo, el Panteón: el cuerpo del edificio, que SAM3 llama columna, y los árboles que lo rodean, que la regla toma por columnas y cubiertas.*

Esta exploración tiene límites. La referencia es el juicio de una sola persona. El acuerdo con una segunda evaluadora fue alto (kappa 0,83), pero se midió sobre 30 de las 102 regiones, con un margen amplio (intervalo de confianza del 95 %: 0,66 a 0,96) y con una sola columna en la muestra, así que no respalda cada categoría por separado. Tres de los cuatro desacuerdos fueron en Los Paraguas. Las regiones salen de la segmentación geométrica, así que una región que mezcla elementos castiga a todos los métodos por igual. Son tres casos de estudio, no una prueba de generalización, y los valores por edificio, con 25 a 40 regiones, tienen márgenes amplios. En el Panteón, el modelo chico se evaluó en 20 de las 40 regiones, por presupuesto, y la referencia tiene una sola columna, así que el resultado de esa clase en ese edificio sale de un único caso.

La conclusión para el pipeline tiene tres partes. Un modelo de visión chico, del tamaño de los que entran en el equipo, no supera a la regla geométrica y su respuesta depende de cómo se formula la pregunta: no conviene sumarlo. Los modelos de gran escala con pregunta cerrada son los más precisos y el resultado en el Panteón es un indicio del potencial de los modelos al momento de generar una segmentación que colabore en la primera aproximación que hace el script geométrico. La segmentación por texto con SAM3 corre en el equipo del pipeline e iguala a la performance del script con el beneficio de que suma categorías nuevas como vegetación y mobiliario, pero su resultado depende de que los textos describan bien cada tipología. Por eso el pipeline propuesto mantiene la regla de la sección 6.3.2 con la revisión manual del visor y suma, cuando el presupuesto lo permite, la consulta a un modelo de gran escala; la segmentación por texto queda como el paso local candidato para proponer las clases que la regla no tiene, siempre que se revisen sus textos para cada tipo de edificio y bajo la misma revisión manual.

<h3 id="cap6-6-3-4">6.3.4 Exploración: reconstrucción geométrica asistida por agente de IA (Blender MCP)</h3>

Otro de los experimentos que se llevaron adelante para esta tesis tiene como protagonista a la posibilidad de automatizar el proceso de modelado 3D con agentes conectados al MCP de programas de modelo, como es el caso de Blender. La prueba de concepto que se realizó se hizo utilizando el último modelo lanzado hasta la fecha por OpenAI llamado GPT-6 Astra (desde Codex; [OpenAI, 2026](#ref-openai-2026)), y su conexión mediante MCP con Blender ([Blender Foundation, 2026](#ref-blender)). El objetivo de este experimento es automatizar el flujo de modelado 3D pero utilizando como base dos componentes claves de este pipeline: la nube de puntos para determinar la precisión del modelo y que los agentes puedan atender la geometría, y el dataset original utilizado para los entrenamientos con el fin que el LLM pueda consultar detalles arquitectónicos y validar visualmente como se ve la obra construida. 

El agente no genera una malla libre a partir de la nube: ajusta geometría paramétrica explícita a los puntos. Los resultados fueron positivos y se pudo validar la precisión de los modelos generados estableciendo una comparativa con la nube de puntos y la distancia promedio: entre el 66% y el 81% de esos puntos quedaron a menos de 0,02 unidades de la superficie ajustada, un promedio que indica el nivel de precisión alto en relación a lo registrado en el procesamiento de SfM. 

![Diagrama de arquitectura del experimento: inputs (nube densa SfM, malla Poisson de referencia, dataset original de imágenes), cadena de herramientas del agente (GPT-6 Astra, Codex, Blender MCP, Blender), el ajuste de geometría paramétrica sobre columnas y cubiertas, el output (escena .blend y export .glb) y la verificación por distancia punto-a-superficie](/content/assets/cap6-mcp-arquitectura.png)

*Figura 6.14 — Arquitectura del experimento de reconstrucción geométrica asistida por agente de IA: inputs, cadena de herramientas (GPT-6 Astra → Codex → Blender MCP → Blender), ajuste de geometría paramétrica y output, con la verificación de distancia punto-a-superficie contra la misma nube de entrada. Fuente: [`build_mcp_architecture_diagram.py`](https://thesis-3d-reconstruction.vercel.app/?script=build_mcp_architecture_diagram.py#scripts).*

![Escena de Blender con el modelo reconstruido de Los Paraguas y el panel del addon Blender MCP, con los cuatro objetos arquitectónicos (dos cubiertas, dos columnas) y la colección de referencias COLMAP ocultas](/content/assets/cap6-paraguas-blender-mcp-escena.png)

*Figura 6.15 — Escena de Blender tras la reconstrucción: cuatro objetos arquitectónicos ajustados a la nube COLMAP, con el panel de Blender MCP a la derecha. Fuente: `captura_blender.png`, `07-modelado/01-paraguas-vicentelopez/`.*

![Render del modelo reconstruido de Los Paraguas: dos cubiertas tipo hongo sobre sus columnas, en perspectiva](/content/assets/cap6-paraguas-reconstruccion-ia-blender.png)

*Figura 6.16 — Los Paraguas, resultado final: render del modelo ajustado, con materiales de interpretación visual (no texturas fotogramétricas).*

| Objeto                                               | Vértices | Caras  | Aristas no manifold | Distancia mediana a la nube (unidades SfM) | Distancia p95 (unidades SfM) |
| ---------------------------------------------------- | -------- | ------ | ------------------- | ------------------------------------------ | ---------------------------- |
| Paraguas 1 — cubierta                                | 24.962   | 25.152 | 0                   | 0,0044                                     | 0,0151                       |
| Paraguas 1 — columna                                 | 384      | 194    | 0                   | 0,0044                                     | 0,0192                       |
| Paraguas 2 — cubierta                                | 24.962   | 25.152 | 0                   | 0,0047                                     | 0,0182                       |
| Paraguas 2 — columna                                 | 384      | 194    | 0                   | 0,0023                                     | 0,0166                       |
| Templete Central — 196 objetos (agregado)            | —        | —      | 0                   | 0,0153                                     | 0,0572                       |
| Panteón Asociación Catalana — 926 objetos (agregado) | —        | —      | 0                   | 0,0580                                     | 0,2877                       |

*Tabla 6.8 — Topología y distancia del modelo ajustado contra una muestra de puntos de la misma nube utilizada para el ajuste, por objeto (Los Paraguas: 8.000 puntos, por objeto) o agregado (Templete Central: 10.000 puntos, sobre sus 196 objetos en conjunto — columnas y cubierta con relieves/accesos; Panteón Asociación Catalana: 10.000 puntos, sobre sus 926 objetos en conjunto — 88 de geometría núcleo y 838 de detalle ornamental/acceso, sin desglose por pieza individual). Fuente: `verificacion_modelo.json` en `07-modelado/01-paraguas-vicentelopez/`, `07-modelado/02-templete-central/` y `07-modelado/03-panteon-asociacion-catalana/` respectivamente.*

**Registro del proceso — Templete Central**

![Nube de puntos densa de Templete Central importada y orientada en Blender como referencia](/content/assets/cap6-templete-proceso-01-nube-alineada.png)

*Figura 6.17 — Templete Central, paso 1: referencia fotogramétrica importada y orientada. Fuente: `07-modelado/02-templete-central/proceso/`.*

![Geometría principal de columnas y cubierta ajustada sobre la nube, antes de agregar relieves y accesos](/content/assets/cap6-templete-proceso-02-estructura-ajustada.png)

*Figura 6.18 — Templete Central, paso 2: geometría principal ajustada, antes de los relieves y accesos.*

![Superposición de la nube de puntos del edificio con las aristas del modelo, usada para verificar la alineación](/content/assets/cap6-templete-proceso-03-superposicion.png)

*Figura 6.19 — Templete Central, paso 3: superposición de la nube y las aristas del modelo para comprobar alineación.*

![Modelo con el patrón de relieves de la cubierta y los accesos ya agregados como detalle interpretativo](/content/assets/cap6-templete-proceso-04-relieves-accesos.png)

*Figura 6.20 — Templete Central, paso 4: etapa de detalle interpretativo (relieves y accesos).*

![Escena final del modelo de Templete Central en Blender tras la revisión geométrica y visual](/content/assets/cap6-templete-proceso-05-final.png)

*Figura 6.21 — Templete Central, resultado final tras la revisión geométrica y visual.*

**Registro del proceso — Panteón Asociación Catalana**

![Nube de puntos densa del Panteón Asociación Catalana importada y orientada en Blender como referencia](/content/assets/cap6-panteon-proceso-01-nube-alineada.png)

*Figura 6.22 — Panteón Asociación Catalana, paso 1: referencia fotogramétrica importada y orientada.*

![Volúmenes arquitectónicos principales ajustados sobre la nube del Panteón](/content/assets/cap6-panteon-proceso-02-volumenes.png)

*Figura 6.23 — Panteón Asociación Catalana, paso 2: volúmenes principales ajustados.*

![Superposición de la nube de puntos del Panteón con las aristas del modelo](/content/assets/cap6-panteon-proceso-03-superposicion.png)

*Figura 6.24 — Panteón Asociación Catalana, paso 3: superposición de la nube y las aristas del modelo para comprobar alineación.*

![Ornamentos del Panteón refinados en Blender: follaje, volutas, medallón e inscripción sobre la fachada](/content/assets/cap6-panteon-proceso-04-ornamentos.png)

*Figura 6.25 — Panteón Asociación Catalana, paso 4: etapa de detalle interpretativo (ornamentos de fachada, acceso, puertas de hierro y barandas).*

![Render final del modelo reconstruido del Panteón Asociación Catalana, con fachada, cúpula, linterna, escalinata y anexo circular](/content/assets/cap6-panteon-proceso-05-final.png)

*Figura 6.26 — Panteón Asociación Catalana, resultado final tras la revisión geométrica y visual. Fuente: `panteon_perspectiva.png`, `07-modelado/03-panteon-asociacion-catalana/`.*

**Conclusión del experimento.** 

El resultado fue muy óptimo, se logró representar de forma automatizada la geometría que representa a cada uno de los edificios en un tiempo acotado y sin intervención manual. El modelo no se aparta de la nube de puntos, y a la vez genera un modelado compuesto por componentes que es más limpio y preciso que la malla texturizada que genera el proceso de SfM. 

Este archivo no solo nos permite acompañar la documentación de los edificios en su archivo digital, sino que además nos habilita a utilizar este output como referencia y punto de partida dentro del procesamiento HBIM que podría derivar en un proyecto de restauración. 

<h2 id="cap6-6-4">6.4 Lineamientos para el archivo digital de patrimonio arquitectónico web</h2>

A partir de la evidencia que se recolecta en función de validar H5 se tomaron las siguientes decisiones, fundamentadas por los lineamientos que proponen las técnicas elegidas en el pipeline:

- **3DGS (Splatfacto) como formato principal de exploración interactiva**, por su combinación de peso liviano (Tabla 5.17), buen desempeño de calidad visual (Tabla 5.7) y compatibilidad directa con visores web (sección 5.6).
- **Descarga dual: el .splat limpio de 3DGS y el .ply segmentado por clase**, uno por cada rama del pipeline (secciones 6.2.2 y 6.2.3) — el archivo digital propone descarga tanto del escenario en .splat como del archivo segmentado .ply para importación en BIM.
- **Metadatos de trazabilidad por modelo**: Cada archivo en el registro data la fecha de relevamiento con el fin de dar trazabilidad a la obra y entender su estadio en el tiempo.

<h2 id="cap6-6-5">6.5 Recomendaciones de infraestructura</h2>

Si bien el hardware utilizado (Capítulo 4, Tabla 4.2) resultó exitoso para cumplir con éxito los casos de estudio de esta tesis y reconstruir cada edificio a partir de los tres métodos planteados, lo cierto es que en algunos casos el tiempo de ejecución de algunos entrenamientos fue demasiado elevado. Como conclusión podemos decir que a nivel básico un hardware como el utilizado cumple las expectativas, pero ante una posibilidad de definir una infraestructura superior consideramos que es probable que los resultados sean superiores. Para un equipo de gestión patrimonial que busque adoptar este pipeline de forma sostenida, se recomienda una GPU con mayor VRAM: entre 8 a 12 GB o más. Este cambio puede generar mejoras como:

- Entrenamientos más rápidos.

- Posibilidad de procesar datasets en alta resolución y más imágenes con el fin de reconstruir en 3D escenas y edificios más complejos y más grandes. 

- La oportunidad de correr en el propio equipo modelos de visión de gran escala: los VLM que mejor reconocen los elementos a partir de las fotografías del relevamiento, y los únicos que se sostuvieron en los tres edificios de la muestra, hoy solo están disponibles como servicio externo. La segmentación por texto (SAM3) ya corre en el equipo del pipeline y suma categorías que la regla geométrica no tiene, pero necesita revisar sus textos para cada tipología (sección 6.3.3).

<h2 id="cap6-6-6">6.6 Síntesis del capítulo</h2>

Este capítulo propone formalizar la propuesta de pipeline de reconstrucción sugerido y establece los conceptos y las conclusiones más relevantes de esta investigación: 

1. Un criterio de selección de técnica según el tipo de objeto patrimonial y el uso previsto (Tabla 6.1), directamente respaldado por la evidencia cuantitativa y cualitativa, que deja fuera de los pipelines definitivos a Nerfacto y no incorpora la combinación de dispositivos de captura ni el preprocesamiento de las imágenes.

2. Un pipeline definitivo documentado que funciona como una síntesis de todo lo aprendido durante esta investigación (sección 6.2). 

3. Una prueba de concepto de segmentación semántica de la nube de puntos con control de calidad manual (sección 6.3.2) y una exploración de la segmentación asistida por modelos de visión (sección 6.3.3): frente a un etiquetado manual de tres edificios, los modelos de visión de gran escala con las fotografías del relevamiento categorizan los componentes mejor que la regla geométrica y son los únicos que se sostienen en los tres casos de la muestra (0,83–0,85 frente a 0,68 en las categorías que comparten). La segmentación por texto proyectada a la nube (SAM3), que corre en el equipo local, queda a la par del script (de 0,68 a 0,71) y un modelo de visión chico (Qwen3-VL-2B) no la supera. El pipeline mantiene la regla geométrica con revisión manual; los modelos de gran escala quedan como consulta opcional y la segmentación por texto como el paso local candidato para sumar las clases que la regla no tiene.

4. Una prueba de concepto de reconstrucción geométrica asistida por un agente de IA con control directo sobre Blender (sección 6.3.4), como alternativa exploratoria a la malla texturizada — validada en los 3 casos de estudio: Los Paraguas, Templete Central y Panteón Asociación Catalana.

5. Lineamientos para el archivo digital web, que ya ofrece para descarga tanto el .splat como el .ply segmentado y que documenta una cronología histórica de registros con el fin de obtener trazabilidad.

El Capítulo 7 retoma algunos de estos puntos para finalizar con futuras líneas de investigación y oportunidades de continuar ampliando lo aprendido. 
