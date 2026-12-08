**<span class="smallcaps">CAPÍTULO 3</span>**

**Caso de estudio y estrategia de adquisición de datos**

El presente capítulo describe el caso de estudio seleccionado para los experimentos comparativos de esta tesis, los criterios que justifican su elección, el equipamiento y protocolo de captura de imágenes utilizados, y el diseño del pipeline de preprocesamiento de datasets con ComfyUI. La información aquí presentada constituye la base operativa sobre la cual se desarrollan el diseño experimental (Capítulo 4) y el análisis de resultados (Capítulo 5).

<h2 id="cap3-3-1">3.1 Criterios de selección de los casos de estudio</h2>

Como se menciona en el capítulo anterior, una parte esencial de esta investigación tiene como foco descubrir qué tipo de variaciones se generarían en los resultados si lo que analizamos son obras arquitectónicas de impronta o naturaleza distinta. Teniendo en cuenta que cada obra de arquitectura cuenta con una geometría, y que la geometría es, por naturaleza capaz de contener complejidad infinita o de ser abruptamente simple, podemos establecer un parámetro de análisis basado en la siguiente variable:

1. Complejidad geométrica

Como bien establecimos, también es necesario que las obras que analicemos sean consideradas patrimonio nacional, porque en definitiva esta investigación busca proponer un archivo digital que pueda aportar a iniciativas de preservación. Por lo tanto, podemos afirmar que otra variable importante es:

2. Valor patrimonial verificable

El presente estudio limita la investigación a la región del territorio argentino, y como bien sabemos hay una vasta obra arquitectónica en todas las provincias del país. Como personalmente me encuentro ubicada en la provincia de Buenos Aires, la selección de obras que voy a analizar se encuentran limitadas dentro de este sector.

3. El Área Metropolitana de Buenos Aires y la Ciudad de Buenos Aires

Otra condición importante del análisis tiene que ver con el acceso a las obras, ya que para generar el procesamiento de las imágenes y los registros que inauguren nuestro dataset es necesario tener acceso exterior a los edificios con el fin de poder registrarlos:

4. Acceso exterior disponible de forma pública

Con estos parámetros quedó definida una selección que compone las siguientes piezas de arquitectura nacional:

1) Los Paraguas de Amancio Williams en Vicente López, Buenos Aires

2) El templete central del Sexto Panteón de Chacarita de Ítala Fulvia Villa

3) Panteón de la Asociación Catalana de Socorros Mutuos (Montepío de Montserrat) en el cementerio de Chacarita.

En el siguiente capítulo se explica en profundidad por qué se eligieron estas obras y cuál es el valor patrimonial que sustentan.

<h2 id="cap3-3-2">3.2 Caso de estudio 1: Los Paraguas de Amancio Williams</h2>

<h3 id="cap3-3-2-1">3.2.1 Justificación como caso de estudio</h3>

El nombre original de esta obra es El monumento al fin del Milenio, pero popularmente se la conoce como Los Paraguas de Amancio Williams. Se encuentra ubicada a metros del Río de la Plata, sobre el Vial Costero de Vicente López. La obra es de fácil acceso porque forma parte de un paseo público junto al río y se trata incluso de un sector habilitado para el vuelo de drones, por lo tanto la creación del registro fotográfico que permitirá la generación del dataset no propone un desafío que involucra permisos especiales. Si bien el diseño de los paraguas es parte de la obra en vida del prestigioso arquitecto Amancio Williams, su ejecución fue un proyecto de Claudio Vekstein, quien lo cuenta en primera persona en la plataforma que documenta parte de su obra ([Vekstein, s.f.](#ref-vekstein-sf)). 

![](/content/assets/cap3-image5.jpg)

*Imagen 3.1 — Captura aérea propia del monumento ubicado en Vicente López, obtenida mediante un drone DJI Neo 2 con el propósito de generar el dataset respectivo.*

La obra, como se puede ver en la imagen 3.1 es una instalación que tiene el fin de funcionar como equipamiento urbano, por lo tanto su geometría es simple y está compuesta por una única pieza, algo que podría facilitar el registro y la obtención de una volumetría tridimensional que logre plasmar las piezas con fidelidad. Otra ventaja es que se trata de dos piezas de un único material: hormigón, por lo tanto esto puede resultar de ayuda al momento de que el procesamiento de las imágenes y la comparativa de cada uno de los algoritmos reconozca la geometría. Estas características la convierten en una candidata ideal para evaluar un nivel de complejidad geométrica bajo.

Por otro lado, la ubicación de la obra supone un contexto a cielo abierto y superficie verde que puede resultar ventajosa para probar el pipeline de limpieza del dataset, en especial aquellos nodos que pueden contener limpieza del fondo, las personas y la fauna que pueda rodear la construcción.

En cuanto al valor patrimonial de la pieza, Luis Müller es uno de los historiadores que más escribió sobre la obra de Amancio Williams y uno de los que sostiene el valor cultural e histórico de los proyectos del diseñador del Movimiento Moderno argentino. La geometría y el diseño de Los Paraguas en realidad deviene de una obra previa del arquitecto: el diseño de las bóvedas cáscara propuesta para materializar un proyecto de Hospitales en Corrientes. Müller en el libro *Amancio Williams: la invención como proyecto* publicado en 2025 sitúa el proyecto de los hospitales para Corrientes —antecedente directo— como un caso que condensa el núcleo central de la arquitectura de Williams y lo coloca en diálogo activo con las principales problemáticas de la arquitectura internacional de la segunda posguerra. Según [Müller (2025)](#ref-muller-2025), Amancio Williams fue uno de los grandes representantes de la arquitectura moderna en Argentina, y posiblemente el que logró mayor reconocimiento internacional dentro de su generación, un factor que hace que su obra esté en la mira dentro de los proyectos de preservación tanto a escala municipal como nacional.

<h3 id="cap3-3-2-2">3.2.2 Desafíos de reconstrucción 3D aplicados a la obra</h3>

Con respecto a esta obra particular de Amancio Williams, presento a continuación un breve desglose de las expectativas técnicas vinculadas a cada tecnología seleccionada para el procesamiento y desarrollo de las volumetrías tridimensionales.

Como se menciona de forma previa, uno de los aspectos más importantes de esta obra está vinculado al diseño de doble curvatura de la cubierta. La literatura analizada en resultados de fotogrametría indica que esta técnica tiene un desempeño bajo cuando la textura es regular (como es el caso de Los Paraguas, donde no hay combinación de texturas sino una única lámina plegada de hormigón). Eso se debe a que la metodología de SfM va reconstruyendo la forma geométrica a partir de un matching de features, y si la textura es pareja en toda la superficie la técnica puede tener dificultades para entender de qué se trata de la misma forma geométrica. Esta dificultad no estaría presente en los otros dos métodos: NeRF y 3DGS porque estas dos técnicas no reconstruyen el 3D emparejando puntos discretos entre imágenes por lo tanto espero que puedan interpretar la geometría de la curva con mayor fidelidad.

Lo que considero una ventaja en cuanto a la facilidad del registro puede volverse una desventaja para el tipo de procesamiento utilizando 3DGS. Como mencionaba en el subcapítulo anterior, que la obra esté a cielo abierto puede ser una ventaja para el preprocesamiento del dataset y también para agilizar la captura del registro con el drone. Pero algo que identificó uno de los autores consultados en el capítulo anterior (Rangelov et al., 2026) es que hay superficies reflectantes, como el agua del río, que pueden complejizar mucho un procesamiento con gaussian splatting. Esto se debe al carácter reflector del agua, y también al movimiento de la misma, lo cual genera variaciones constantes que pueden alterar el procesamiento.

<h2 id="cap3-3-3">3.3 Caso de estudio 2: Los templetes del Sexto Panteón de Chacarita de Ítala Fulvia Villa</h2>

<h3 id="cap3-3-3-1">3.3.1 Justificación como caso de estudio</h3>

Esta obra se realizó en el contexto de un proyecto de la Dirección General de Arquitectura y Urbanismo de la Ciudad de Buenos Aires y tuvo a la arquitecta Ítala Fulvia Villa como responsable del proyecto. Hay mucha literatura al respecto que confunde la autoría de esta obra y se la atribuye a Clorindo Testa ([ModernaBuenosAires.org, s.f.](#ref-modernabuenosaires-sf)), el célebre arquitecto argentino que fue aparte del proyecto pero colaboró como pasante del equipo de Ítala. Lea Namer es la investigadora que en el año 2024 publica *Chacarita Moderna: la necrópolis brutalista de Buenos Aires* ([Namer, 2024](#ref-namer-2024)) y tras una exhaustiva investigación define con detalle los roles de ambos arquitectos durante el proyecto. El mismo libro es el que destaca la obra y su carácter patrimonial cuando dice que: “no existe en ningún otro lugar del mundo una arquitectura funeraria comparable a la del Sexto Panteón, lo que la posiciona como la primera y mayor experimentación de arquitectura moderna aplicada al ámbito funerario de su escala.”

Para los intereses de esta investigación se trata de una obra de acceso público porque se encuentra emplazada dentro del Cementerio de Chacarita. Si bien el proyecto es un desarrollo extenso que incluye también los pasadizos subterráneos y una serie de intervenciones urbanas, lo que vamos a tomar como objeto de estudio son los templetes del sexto panteón, que están conformados por una cubierta de carácter brutalista que corona el acceso al sector subterráneo donde se encuentran los nichos.

Al igual que la obra de Los Paraguas, el templete se encuentra liberado en todos sus extremos y emplazado en un contexto natural, que permite el recorrido de la obra en todo su perímetro, algo que facilita mucho el registro en drones y cámaras con recorridos perimetrales.

A nivel complejidad geométrica podemos decir que esta obra es más compleja que los Paraguas, pero a la vez la resolución material fue llevada a cabo con un mismo material en distintos estados y condiciones, como lo es el hormigón. Esto la posiciona como una candidata perfecta para elevar el nivel de complejidad del estudio a nivel geométrico, pero sin sacrificar complejidad que pueda conseguirse por combinación de materiales.

No caben dudas de que la obra de Ítala Fulvia Villa es de interés patrimonial, no solo por lo plasmado en el libro de Namer sino también por la realidad que acompaña a la obra: hoy la mayor parte de los recorridos turísticos que se realizan en el interior del cementerio tienen como eje la visita al Panteón y la valoración de la figura de la arquitecta.

![](/content/assets/cap3-image6.jpg)

*Imagen 3.2 — Captura aérea propia del Templete Central del Panteón Sexto en el Cementerio de Chacarita, obtenida mediante un drone DJI Neo 2 con el propósito de generar el dataset respectivo.*

<h3 id="cap3-3-3-2">3.3.2 Desafíos de reconstrucción 3D aplicados a la obra</h3>

A diferencia del análisis que hicimos con Los Paraguas y las dificultades que podría tener un procesamiento de SfM por sobre una geometría de una misma materialidad, podemos afirmar que en esta obra podría ocurrir el caso opuesto. Si bien los templetes son de hormigón, este tipo de hormigón presenta variaciones en la materialidad que pueden beneficiar el procesamiento de fotogrametría. Esto se puede ver en variaciones de tono y en la utilización del hormigón pero implementando diversas texturas. A su vez una superficie con mayor espectro de color puede beneficiar altamente los procesamientos de NeRF y 3DGS, lo cual hace que las tres tecnologías puedan tener un rendimiento esperado positivo al momento de identificar la geometría general de la obra.

Hay nervaduras que generan un patrón repetitivo y que al sol genera sombras sobre la superficie, esta variación en las sombras, si el registro ocurre durante una franja horaria amplia puede generar dificultades al momento de procesar con SfM. NeRF y 3DGS pueden tener un desafío muy parecido, ya que ambas tecnologías asumen que el momento del registro es un mismo instante. Por lo tanto el desafío general al momento de crear el dataset de esta obra es lograr el registro integral de la obra en el menor tiempo posible, así las variaciones de sol son mínimas.

La cara inferior de la losa, vista desde el pórtico, solo es visible desde ángulos muy oblicuos y con poca luz directa. Es esperable que SfM tenga dificultad para triangular esta zona con precisión, mientras que NeRF y 3DGS podrían interpolar mejor la geometría en esa zona. Para conseguir esto es necesario garantizar una cobertura lo más completa posible de la obra desde todo su perímetro.

<h2 id="cap3-3-4">3.4 Caso de estudio 3: El Panteón de la Asociación Catalana de Socorros Mutuos (Montepío de Montserrat)</h2>

<h3 id="cap3-3-4-1">3.4.1 Justificación como caso de estudio</h3>

Esta pieza de arquitectura se encuentra en el cementerio de Chacarita y pertenece a la Asociación Catalana de Socorros Mutuos Montepío de Montserrat, fundada en 1857. La asociación tuvo un primer panteón en el cementerio de la Recoleta, sobre un terreno arrendado en 1858, y en 1899 trasladó su panteón a Chacarita, donde en 1907 obtuvo el terreno a perpetuidad ([Asociación Catalana, s.f.](#ref-asociacion-catalana-sf); [Castiglione, 2016](#ref-castiglione-2016)). El traslado se dio después de que la Municipalidad prohibiera nuevos sepelios en la Recoleta, a mediados de la década de 1890 ([Fernández, 2011](#ref-fernandez-2011)). Las fuentes consultadas no dan el año de proyecto ni el de inauguración del edificio que hoy se conserva. Una nota periodística atribuye su diseño al arquitecto Santiago Barris y su construcción a Bruguera y Noguera ([LA NACION, 2024](#ref-lanacion-2024)).

Actualmente el Panteón Catalán es una de las visitas del evento OpenHouse, que todos los años convoca a visitantes de todo el país que buscan recorrer y conocer la historia de las obras que construyen el patrimonio local. Si analizamos la obra podemos afirmar que contiene varios aspectos que la hacen una pieza capaz de representar el valor ornamental y la complejidad geométrica alta que esperamos para este caso de estudio. 

Su estilo tiene una tendencia modernista vinculada a la arquitectura catalana, y es una expresión de obras que, si bien se realizaron en Argentina, llevan en su estilo y en su ejecución referencias del origen de sus diseñadores y su fin, en este caso la cultura catalana. La Comisión Nacional de Monumentos asocia a la Asociación Catalana con «el Modernismo como emblema de lo catalán» ([CNMLBH, s.f.](#ref-cnmlbh-sf)), aunque otra autora lo describe como ecléctico con partes neoclásicas ([Castiglione, 2018](#ref-castiglione-2018)).

Si bien hay poca literatura que destaque su valor patrimonial de forma directa, sus características y su validado valor turístico la convierten en una candidata apta como caso de estudio: su cuerpo principal remata en una cúpula cuadrada ([Castiglione, 2018](#ref-castiglione-2018)) y su acceso secundario en una cúpula más pequeña, una característica distintiva; la dirección técnica de la construcción de la capilla fue confiada al escultor Torcuato Tasso Nadal ([Asociación Catalana, s.f.](#ref-asociacion-catalana-sf)), a quien también se atribuyen los frescos del interior ([Castiglione, 2018](#ref-castiglione-2018)); y su construcción lleva el sello de Bruguera y Noguera ([LA NACION, 2024](#ref-lanacion-2024)).

![](/content/assets/cap3-image4.webp)

*Imagen 3.3 — Captura aérea propia de El Panteón de la Asociación Catalana de Socorros Mutuos (Montepío de Montserrat) en el Cementerio de Chacarita, obtenida mediante un drone DJI Neo 2 con el propósito de generar el dataset respectivo.*

<h3 id="cap3-3-4-2">3.4.2 Desafíos de reconstrucción 3D aplicados a la obra</h3>

Su emplazamiento la convierte en una obra posible debido a su fácil acceso, el panteón, a diferencia de otras piezas de arquitectura funeraria, no tiene edificios linderos y se posiciona sobre un lote de esquina teniendo libre todo el perímetro para su recorrido en 360 grados. Una de las dificultades de su ubicación puede estar en la presencia cercana de arboledas altas que puedan generar distracciones durante el registro y también la posibilidad de que existan aves o peatones cerca que también imposibiliten la obtención de un dataset limpio.

En cuanto al uso de fotogrametría como técnica de reconstrucción podemos predecir que posiblemente sea la técnica con mayor dificultad para lograr una reproducción fiel de la obra. El principal desafío va a estar en la reproducción de ornamentos y elementos decorativos de la fachada que pueden resultar repetitivos, esto por lo general genera un problema clásico para el emparejamiento de puntos de interés, porque elementos muy similares entre sí generan correspondencias falsas y duplicados. Por otro lado la presencia de texturas y manchas en la superficie, posiblemente por el deterioro, puede llegar a jugar a favor del procesamiento porque le va a permitir identificar diferencias en la materialidad que va a colaborar en reproducir geométricamente la obra.

En cuanto a NeRF es posible que los resultados sean más óptimos, en especial en aquellas superficies donde hay huecos u orificios, ya que este tipo de procesamiento suele identificar con éxito las superficies discontinuas incluso ante falta de datos. También se espera que las superficies que presentan la misma materialidad como la cúpula logren una interpretación correcta de su geometría

El procesamiento con gaussian splatting es posiblemente el que más incógnitas represente: como se inicializa a partir de la nube de SfM, es probable que herede los mismos huecos en las zonas de sombra y que la geometría repetitiva de las columnas y la balaustrada genere ruido, algo consistente con lo que ya está documentado en el Capítulo 2 sobre la sensibilidad de este tipo de procesamiento.

Lo interesante de este caso de estudio es descubrir como el deterioro de la pieza pueda empezar a jugar un factor adicional en la reproducción, viendo que tan lejos llegan los algoritmos de reproducción al momento de replicar desgastes de pintura, manchas de humedad o incluso irregularidades o daños en las superficies. Es por eso que este ejemplo se presenta como un nivel de complejidad superior a los anteriores donde las formas eran más simples y las superficies más regulares.

<h2 id="cap3-3-5">3.5 Equipamiento de captura</h2>

<h3 id="cap3-3-5-1">3.5.1 Cámara Insta360</h3>

Entre los dispositivos de captura propuestos para esta investigación se encuentra la cámara Insta360. La cámara cuenta con un gran angular que hace que el angulo de captura sea amplio y por ende se optimiza mucho el dataset y el procesamiento de las imágenes. Por otro lado también se trata de un dispositivo portable, pequeño y fácil de trasladar, por lo tanto representa un tipo de equipamiento cómodo para realizar los registros. Pero, pese a estas características, la elección de esta cámara estuvo fundamentada por datos concretos que aparecieron durante la investigación del estado del arte: hay antecedentes del uso de cámaras Insta360 para generación de nube de puntos, y en concreto una investigación elaborada por [Morena (2022)](#ref-morena-2022) y titulada *"Application of Action Camera Video for Fast and Low-Cost Photogrammetric Survey of Cultural Heritage."* pretende validar la utilización de esta cámara en procesos de fotogrametría (en el año 2022 aún no había metodologías más recientes como gaussian splatting, por eso la limitación de su alcance), y obtiene conclusiones bastante sorprendentes sobre la capacidad de la cámara y una comparativa con sistemas láseres: Morena validó la nube de puntos generada a partir de video de una Insta360 ONE R contra el modelo de referencia de un escáner láser de precisión (Leica HDS7000, un modelo que tiene un costo promedio de diez mil dólares), encontrando que aproximadamente el 93% de los puntos procesados se encontraban dentro de un margen de 3 cm respecto al modelo de referencia. Esa investigación se hizo con un modelo anterior, la Insta360 ONE R, por lo que esta tesis toma su resultado como un indicio para la X5 y no como una validación.

Otro aspecto importante de las conclusiones de esta publicación, es que la autora no tuvo que realizar calibraciones o configuraciones especiales para lograr dichos resultados, simplemente utilizó la cámara en su configuración estándar y realizó recorridos sin siquiera contar con trípodes ni accesorios de captura especiales.

Para los propósitos de reconstrucción 3D a partir de imágenes, se propone utilizar la cámara en modo de captura estándar (no omnidireccional), extrayendo fotogramas individuales del video capturado. El uso del modo de gran angular permite cubrir mayor área de fachada por fotograma, reduciendo la cantidad total de imágenes necesarias y por ende, optimizando el tiempo de procesado de las mismas para obtener resultados relevantes.

<h3 id="cap3-3-5-2">3.5.2 Drone DJI Neo 2</h3>

El Neo 2 es uno de los modelos más recientes de la compañía DJI por lo tanto hay escasa literatura académica que pueda vincular este dispositivo a conclusiones validadas de forma empírica por otros investigadores. El modelo salió al mercado el 13 de noviembre de 2025, menos de un año antes de los relevamientos de esta tesis. Sin embargo, hay investigaciones académicas de uno de sus modelos antecesores, el DJI Neo 1 y DJI Mini 4 Pro, y podemos apreciar que hay una adopción ascendente de este tipo de dispositivos al momento de dar soporte a investigaciones académicas.

| **Evidencia** | **Año** | **Dominio** | **Fuente** |
| --- | --- | --- | --- |
| DJI Neo 2: lanzamiento oficial | 2025 | Captura visual ligera, seguimiento automático y operación recreativa | Documentación del fabricante |
| Vigilancia con DJI Neo | 2025 | Vigilancia con computer vision | [Arab y Bingi (2025)](#ref-arab-2025) |
| Detección y ranging con DJI Neo | 2025 | Detección de UAV y estimación monocular de distancia | [Wang et al. (2025)](#ref-wang-2025) |
| Inspección de pavimentos con DJI Mini 4 Pro | 2025 | Inspección de infraestructura y procesamiento de imágenes | [Poma et al. (2025)](#ref-poma-2025) |
| Navegación BEV con ortomosaico de DJI Neo | 2026 | Ortomosaicos, representación BEV y navegación robótica | [Wang et al. (2026)](#ref-wang-2026) |
| Certificación EASA y soporte técnico del DJI Neo 2 | 2026 | Clasificación regulatoria, seguridad operacional y características técnicas | Documentación de EASA y del fabricante |

*Tabla 3.1 — Antecedentes académicos y técnicos del DJI Neo 2 y de sus modelos antecesores, por año y dominio de aplicación.*

Podemos afirmar que no se encontró evidencia del uso de DJI Neo 2 en aplicativos e investigaciones vinculadas a la generación de 3D a partir de métodos de computer vision, por lo tanto no se localizaron trabajos previos que lo usen para este fin. Sin embargo lo que se puede visualizar en el diagrama que se encuentra a continuación es una adopción gradual en el ámbito académico. A continuación voy a describir de forma breve lo que aportaron cada uno de estos hitos: el trabajo de [Arab y Bingi (2025)](#ref-arab-2025) demostró la viabilidad para captura aérea aplicada a vigilancia y detección de objetos mediante técnicas de computer vision. [Wang et al. (2025)](#ref-wang-2025), a través de ADG-YOLO, aportaron evidencia sobre su estabilidad de vuelo y utilidad en tareas de detección y estimación de distancias; por su parte, [Poma et al. (2025)](#ref-poma-2025) validaron el empleo en procesos automatizados de inspección de infraestructura. En 2026, PathPainter ([Wang et al., 2026](#ref-wang-2026)) amplió estos antecedentes al utilizar imágenes capturadas con un DJI Neo para generar un ortomosaico georreferenciado destinado a la navegación robótica. Finalmente, la certificación de EASA y la documentación técnica oficial consolidaron la caracterización operativa del DJI Neo 2.

Si bien, como se indica con anterioridad no hay evidencia empírica de que este dispositivo es idóneo para la investigación, hay otras características del modelo que lo convierten en un candidato perfecto para el fin de la captura de imágenes en altura. Se trata de un dispositivo de apenas 151 gramos, que cabe en la palma de la mano y que puede guardarse en cualquier bolsillo de amplia dimensión. Es portable y su autonomía es de 19 minutos, una variable que no complica en absoluto el registro continuo en edificios de las dimensiones propuestas dentro de los casos de uso. Su carga es rápida y se puede operar desde cualquier dispositivo móvil sin contar con controles o accesorios adicionales. Su costo es el más bajo del mercado (entre 500.000 pesos y 600.000 pesos, dependiendo del proveedor), lo cual lo convierte en un dispositivo accesible para aquellos que quieran explorar la implementación de drones para generación de 3D con bajos costos.

![](/content/assets/cap3-image1.png)

*Imagen 3.4 — Línea de tiempo de la adopción del DJI Neo y del DJI Neo 2 en la literatura, entre 2025 y 2026: del lanzamiento del Neo 2 y los primeros usos en vigilancia, detección e inspección de pavimentos, al ortomosaico para navegación robótica de PathPainter y a la certificación EASA con la documentación técnica oficial.*

<h2 id="cap3-3-6">3.6 Protocolo de captura de imágenes</h2>

<h3 id="cap3-3-6-1">3.6.1 Diseño del recorrido de captura</h3>

El protocolo de captura es lo que va a definir el diseño de la trayectoria de la cámara alrededor del edificio con el fin de obtener como resultado el dataset que permita operar como base del procesamiento de las tres tecnologías mencionadas. Este protocolo por ejemplo incluye una altura definida, una velocidad de desplazamiento particular y también un patrón de registro y recomendaciones vinculadas al momento de la captura del video o la secuencia de imágenes. El fin de estas recomendaciones tiene como objetivo lograr una captura que sea uniforme y completa, de forma tal que los algoritmos de reconstrucción puedan comprender la geometría general y específica de cada una de las partes del edificio.

El primer paso para definir este diseño es consultar el estado del arte vinculado a registros y recorridos recomendados con el fin de obtener un dataset completo y útil para nuestro propósito. Una de las investigaciones más sólidas consultadas para empezar a entender cuál es el patrón de registro más recomendado está dada por la investigación de los autores de la publicación: *"Evaluating 3D Reconstruction: A Side-by-Side Comparison of NeRF and Gaussian Splatting." (2026)* ([Rangelov et al., 2026](#ref-rangelov-2026)), allí definen diagramas específicos como propuesta de captura y llegan a la conclusión de que la mejor trayectoria está compuesta por una serie de recorridos en forma de bucle alrededor del edificio cubriendo al menos 3 alturas: media, baja y alta.

Una publicación previa, que data del 2022 titulada *“Mip-NeRF 360: Unbounded Anti-Aliased Neural Radiance Fields”* ([Barron et al., 2022](#ref-barron-2022)) propone que los trayectos dispongan un recorrido de 360 grados alrededor del objetivo de la captura, pero también establece que el ángulo y la altura deben ser fijos. Algo interesante es que la publicación de Rangelov et al. propone lo contrario y asegura que el recorrido con múltiples alturas mejora la fidelidad en especial en construcciones de carácter vertical que pueden llegar a tener ornamentos o geometrías complejas. ![](/content/assets/cap3-image3.jpg)

*Imagen 3.5 — Esquema de recorrido de captura en tres bucles cerrados y concéntricos, a alturas crecientes alrededor de la obra, numerados de la más baja a la más alta.*

Teniendo en cuenta que las publicaciones más recientes sostienen que la mejor técnica es la de bucles con distintas alturas, y sólo papers y publicaciones vinculadas a la construcción utilizando NeRF sostienen que es importante una única altura durante los recorridos voy a implementar este criterio como el válido y más recomendado. En promedio el despegue del drone debería garantizar un primer recorrido a una altura de entre 1 a 1.5 metros, mientras que el segundo recorrido debería contener la altura media del edificio y el último recorrido debería contener el remate. La existencia de entre dos a tres recorridos va a depender de la altura del edificio: para proyectos de hasta dos plantas con dos recorridos se establece una cobertura suficiente, mientras que para las obras que tengan más de 6 metros de alto se recomienda un tercer recorrido que permita extender la zona de cobertura.

![](/content/assets/cap3-image2.jpg)

*Imagen 3.6 — Esquema de recorrido de captura alternativo: un único bucle continuo que asciende en espiral alrededor de la obra, sin altura fija.*

<h3 id="cap3-3-6-2">3.6.2 Condiciones de captura</h3>

La bibliografía consultada ya plantea algunos consejos acerca de las condiciones de captura y aquellas variables que pueden incidir en la creación de un dataset óptimo para la reconstrucción en tres dimensiones. El texto "Impact of Data Capture Methods on 3D Reconstruction with Gaussian Splatting." ([Rangelov et al., 2025](#ref-rangelov-2025)) rescata la importancia de mantener condiciones climáticas constantes durante el registro y buscar la menor alteración posible de iluminación en la escena al momento de la captura. Otra variable importante que destaca la publicación es el entorno de la obra: lo registrado tiene que estar inmerso en un entorno de áreas espaciales amplias. Este factor está vinculado a la posibilidad de obtener un registro en todos los ángulos y conseguir cierta separación entre la pieza a registrar y su entorno, cuando más “limpio” sea el vínculo entre la obra y su contexto más posibilidades hay de conseguir mayor información acerca de las texturas y una correcta interpretación de la geometría al momento de procesar los algoritmos de reconstrucción.

Hay una investigación en concreto que apunta de lleno a dos temas que se abordan en esta tesis, por un lado las condiciones de luz durante el momento del registro y por otro la reconstrucción orientada a proyectos de preservación, el nombre es: "Evaluating the Impact of Lighting Conditions on Photogrammetric Acquisition of Cultural Heritage." ([Gangi et al., 2025](#ref-gangi-2025)). A diferencia de esta tesis, esta investigación evalúa la técnica de fotogrametría orientada al escaneo de objetos, esculturas y piezas que representen cierto valor histórico. La conclusión de este autor sobre la iluminación y las condiciones de captura aporta un dato interesante acerca del rol del ISO de la cámara: generalmente cuando las condiciones de iluminación son malas en un registro cualquier fotógrafo suele compensar esta falta de luz con un valor de ISO más alto durante el registro para generar una compensación. Lo que indican los autores es que esta compensación deteriora mucho el dataset y genera una reconstrucción pobre cuando la técnica implementada es SfM. Si bien la interpretación de la geometría general continúa siendo constante el mayor diferencial se nota en los puntos de referencia (también llamados tie points) y esto genera un error de reproyección que va deteriorándose de forma constante a medida que el valor de ISO se incrementa.

Otra condición de captura es la dependencia de la luz solar natural. Por lo tanto los registros tienen que hacerse de día para obtener luz natural, priorizando las horas en las cuales la presencia del sol puede ser continua o mostrar poca variación en el efecto que genera dicha presencia en las sombras que proyectan los edificios.

Esta tesis pone el foco en registros de exteriores de edificaciones que puedan considerarse patrimonio nacional, por lo tanto es importante que los responsables de realizar los registros puedan tener acceso completo al edificio en su exterior. Mientras elaboraba una preselección de obras para la investigación consideré la posibilidad de sumar entre los edificios a la Parroquia Nuestra Señora de Fátima, una obra célebre del arquitecto Claudio Caveri que se encuentra ubicada sobre Av. Libertador en Martínez y que forma parte de los edificios que el Municipio de San Isidro protege por su carácter de Patrimonio Nacional. La pieza refleja un tipo de arquitectura nacional llamada “casa blanquismo” del que Caveri fue referente ([de la Fuente, 2021](#ref-de-la-fuente-2021)), por lo tanto se trata de una construcción más que valorada dentro del catálogo nacional. El desafío de este edificio estaba dado por su emplazamiento, si bien el frente de la Iglesia es de público acceso porque se encuentra vinculado a un atrio sobre la avenida antes mencionada, la obra no es accesible en uno de sus laterales, porque contiene un patio interno vinculado a un edificio lindero que forma parte de las edificaciones de la congregación, por lo tanto la posibilidad de realizar un registro en todo el perímetro de la obra quedaba fuera de las posibilidades de la investigación. Lo que parecía un bloqueo en realidad descubrió una nueva condición de este proyecto: para registrar el edificio público es necesario tener acceso a todo el perímetro de la construcción para conseguir un dataset que refleje toda la complejidad de la obra.

<h3 id="cap3-3-6-3">3.6.3 Parámetros de captura del video</h3>

La captura de video con el drone DJI Neo 2 tiene dos configuraciones: la opción manual y la opción pro. En la selección manual el dispositivo se ajusta a la luz solar y establece una configuración de ISO, velocidad de obturación y compensación de exposición automática. El usuario puede elegir distintos tipos de resolución, pero para los fines de esta investigación todos los registros con este drone van a guardarse en 4k. Teniendo en cuenta que un alto valor de ISO puede degradar la calidad del dataset para algoritmos de reconstrucción de SfM y que los registros van a realizarse en plena luz del día, se opta por elegir una configuración manual de ISO considerando que la cámara va a seleccionar un ISO bajo gracias a la compensación de la luz solar exterior. Se prioriza una disposición horizontal de la imagen y una grabación a 60 frames por segundo (50 en el relevamiento de Los Paraguas), este segundo parámetro está vinculado a la posibilidad de obtener más frames del video y posibilitar una selección y preprocesamiento más enriquecido al momento de trabajar con el material obtenido.

Otro parámetro de configuración personalizado es la cantidad de frames por segundo durante la captura, en este caso se establece 60 frames por segundo, de forma tal que el video obtenido tenga la misma cantidad de fps que el registro en el otro dispositivo. El objetivo de este setup es empatar de la forma más homogénea posible la configuración de ambos dispositivos con el fin de obtener un único dataset que requiera la menor cantidad posible de procesamientos o ajustes adicionales.

| Dispositivo        | DJI Neo 2 |
| ------------------ | --------- |
| Tipo de navegación | Manual    |
| Formato de salida  | .mp4      |
| FPS de grabación | 60 (50 en Los Paraguas) |
| Formato            | Apaisado  |
| Relación           | 16:9      |

*Tabla 3.2 — Parámetros de captura configurados en el DJI Neo 2: navegación manual, salida .mp4 grabada a 60 fps (50 en Los Paraguas), formato apaisado y relación de aspecto 16:9.*

Para la cámara Insta360 el usuario puede elegir si utilizar la cámara con un gran angular pronunciado o si filmar directamente con los dos lentes obteniendo un resultado de 360 grados. El primer enfoque fue mejor para los registros, ya que la disposición de 360 grados implica un preprocesamiento más intensivo: esto ocurre porque el usuario que captura las imágenes queda capturado dentro de la imagen panorámica que obtiene como resultado. Una aclaración importante es que en junio de 2026, RealityScan, uno de los software más utilizados para procesamiento con SfM incluye soporte para imágenes 360, lo que facilita mucho la implementación de un pipeline de reconstrucción 3D utilizando este tipo de imágenes panorámicas que ofrece Insta360. El motivo por el cual esta tesis no incluye esto en su pipeline de investigación es que RealityScan no ofrece tantas posibilidades de configuración como otros softwares open source que permiten configurar de forma más específica las variables de salida de SfM, como por ejemplo NerfStudio. Por ese motivo este proyecto de investigación no utiliza las imágenes panorámicas de Insta360 y en su lugar utiliza las posibilidades de captura de video haciendo uso del gran angular de la cámara. Lo que queda fuera es ese modo panorámico, no la herramienta: RealityScan se usó con video convencional para resolver el SfM de algunos datasets (Capítulo 4, sección 4.4.3). A continuación se especifican los parámetros de salida configurados al momento de realizar capturas con este dispositivo:

- Se elige la relación de 16:9, es decir, una disposición apaisada de las imágenes. Esta selección busca que el resultado obtenido pueda emparejarse mejor con el output de los videos generados por el drone ante la posibilidad de generar un dataset único con ambos registros.

- La resolución obtenida es 4K.

- La captura tiene una configuración de 60 frames por segundo.

Estos parámetros de configuración tienen como finalidad que los registros obtenidos con este dispositivo sean lo más ‘parecidos’ posible a los registros obtenidos con el drone. La principal diferencia entre ambos dispositivos no está en la calidad del registro de salida, sino en el lente de la cámara. Los lentes de la cámara Insta360 son lo que se conoce como ‘lentes ojo de pez’, que tienen un campo de visión muy amplio, 180 grados en cada uno de los lentes. Por otro lado, la cámara del DJI Neo 2 tiene un lente plano y un campo de visión fijo. Esa diferencia de lentes no se resuelve igualando la resolución y los fps: al combinar ambos registros en un único dataset hay que decidir cómo se declaran las cámaras en el proceso de SfM, un aspecto que se analiza en el Capítulo 5 (sección 5.5).

Un factor que se busca validar durante esta investigación tiene que ver con la posibilidad de generar un dataset con distintos registros y distintas cámaras, es por eso que se va a buscar comparar los resultados de un registro compuesto. Para apoyar esta hipótesis se propone como referencia las conclusiones de una de las publicaciones consultadas en la bibliografía: ‘*3D Gaussian Splatting for Modern Architectural Heritage: Integrating UAV-Based Data Acquisition and Advanced Photorealistic 3D Techniques’,* los autores de esta investigación proponen un registro híbrido que incluye imágenes obtenidas con un drone DJI Mini 2 y fotografías DSLR terrestres de alta resolución. Este caso empírico nos permite validar que es posible la combinación de imágenes de distintas fuentes y sobre todo la posibilidad de combinar dispositivos que permitan un registro fiel terrestre y uno aéreo.

<h3 id="cap3-3-6-4">3.6.4 Resumen del dataset obtenido</h3>

El siguiente gráfico da cuenta de la cantidad de frames que se van a estar analizando para esta tesis con el fin de validar las distintas hipótesis vinculadas a los casos de estudio. Estos datasets fueron capturados en formato de video y luego fueron extraídos como frames utilizando la herramienta de línea de comando de Windows en Powershell **ffmpeg** ([FFmpeg Developers, 2026](#ref-ffmpeg)). La extracción se hizo a una tasa mucho menor que la de grabación: dos fotogramas por segundo en el Templete y el Panteón, y uno por segundo en Los Paraguas. Solo la del Panteón con el DJI quedó registrada en el comando; las demás se reconstruyeron dividiendo la cantidad de fotogramas por la duración de cada video.

![Resumen de la sesión de captura por caso de estudio](/content/assets/cap3-resumen-captura-por-caso.png)

*Imagen 3.7 — Duración total de video y fotogramas extraídos, por caso de estudio y dispositivo (suma de todos los vuelos y videos de cada uno; el detalle por dataset está en la Tabla 3.3).*

| Dataset | Videos y duración | Grabación y extracción | Fotogramas extraídos | Con pose tras el SfM | Tamaño |
| --- | --- | --- | --- | --- | --- |
| Los Paraguas, DJI Neo 2 (único) | 1 video, 12 min 17 s | 50 fps; 1 por segundo | 737 (se usaron 707, sin los primeros 30 s) | 707 | 4,82 GB |
| Templete Central, DJI Neo 2: solo DJI (vuelo del 23/08) | 1 video, 10 min 20 s | 60 fps; 2 por segundo | 1234 | 1232 | 4,87 GB |
| Templete Central, DJI Neo 2: parte DJI del híbrido (vuelo del 09/08) | 1 video, 4 min 4 s | 60 fps; 2 por segundo | 487 | ver sección 5.5 | 1,80 GB |
| Templete Central, Insta360 X5: solo Insta360 y parte del híbrido | 2 videos, 2 min 34 s | 60 fps; 2 por segundo | 307 | 306 | 1,23 GB |
| Panteón Asociación Catalana, DJI Neo 2: solo DJI (vuelo del 22/08) | 1 video, 12 min 33 s | 60 fps; 2 por segundo | 1507 | 1506 | 6,50 GB |
| Panteón Asociación Catalana, DJI Neo 2: parte DJI del híbrido (vuelos del 09/08) | 3 videos, 5 min 4 s | 60 fps; 2 por segundo | 608 | ver sección 5.5 | 2,72 GB |
| Panteón Asociación Catalana, Insta360 X5: solo Insta360 y parte del híbrido | 2 videos, 3 min 2 s | 60 fps; 2 por segundo | 365 | 311 | 1,46 GB |

*Tabla 3.3 — Material capturado por dataset: videos, duración, tasa de grabación, tasa de extracción, fotogramas extraídos, imágenes con pose tras el SfM y tamaño de los videos. «60 fps» es el valor nominal (59,94). Solo la extracción del Panteón con el DJI está registrada en el comando; las demás tasas se calcularon dividiendo los fotogramas por la duración del video. «Con pose» es la cantidad de imágenes que el SfM logró ubicar en el dataset de cada dispositivo por separado (Capítulo 4, Tabla 4.7); el registro de los datasets híbridos se presenta en el Capítulo 5 (sección 5.5). Fuente: metadata de video (ffprobe) sobre los archivos originales y conteo de las carpetas de fotogramas.*

Como incidencia de captura: en Templete Central y Panteón Asociación Catalana el registro DJI se realizó en dos fechas. El 9 de agosto se hicieron vuelos cortos (uno en el Templete y tres en el Panteón), cuyas imágenes integran los datasets híbridos; el 22 y el 23 de agosto se hizo un vuelo largo por edificio, del que sale el dataset solo DJI. Los Paraguas se cubrió en un único vuelo continuo.

<h2 id="cap3-3-7">3.7 Pipeline de preprocesamiento con ComfyUI</h2>

<h3 id="cap3-3-7-1">3.7.1 Justificación del preprocesamiento</h3>

Uno de los primeros antecedentes en materia de publicaciones que habla de la necesidad de plantear un preprocesamiento de los datos antes de someter al registro a los algoritmos de reconstrucción es la publicación “*An Advanced Pre-Processing Pipeline to Improve Automated Photogrammetric Reconstructions of Architectural Scenes.* Remote Sensing” ([Gaiani et al., 2016](#ref-gaiani-2016)). El paper es de 2016 y plantea la necesidad de generar un pipeline de procesamiento de cara a una reconstrucción basada en el algoritmo de fotogrametría. Lo valioso de este hallazgo es que los autores basan su investigación en la reconstrucción de escenas arquitectónicas, un punto en común con el foco de esta tesis, y por otro lado lo que identifican los autores es que hay una serie de variables que pueden influir negativamente en el procesamiento y que están dadas por los siguientes factores: el desenfoque producto del movimiento, el ruido que puede generar en las imágenes los sensores de captura y los artefactos de compresión terminan generando una degradación en el pipeline de fotogrametría que afecta negativamente los resultados. Lo que los autores proponen a modo de solución es un preprocesamiento que incluya los siguientes pasos:

1) Corrección de color

2) Reducción de ruido

3) Transformación a escala de grises

Otro antecedente más reciente, publicado en el año 2022 fue creado por el equipo responsable de la publicación “*Analysing Key Steps of the Photogrammetric Pipeline for Museum Artefacts 3D Digitisation”* ([Farella et al., 2022](#ref-farella-2022)). Los investigadores en este caso encaran un proyecto de digitalización de piezas patrimoniales de museos y el algoritmo que utilizan también es SfM. En este caso enfocan las tareas de preprocesamiento en dos variables concretas:

1) Corrección de desenfoque por profundidad de campo

2) Enmascaramiento de fondo

Lo que consideran los autores es que estas dos operaciones mejoran mucho el tiempo de procesamiento del algoritmo cuando tiene que reconstruir las piezas, y por otro lado el resultado que obtienen es superior a las pruebas que realizan de forma previa sin preprocesamiento.

Con la llegada de los algoritmos de procesamiento NeRF nació en la literatura de investigación asociada a este método el concepto de ‘distractores’. Este término ya lo abordamos con anterioridad y hace referencia a aquellos objetos que pueden llegar a distraer al algoritmo de la identificación geométrica de la pieza central: pueden ser autos, aves, personas, bicicletas, etc. La publicación *‘NeRF in the Wild: Neural Radiance Fields for Unconstrained Photo Collections.’* ([Martin-Brualla et al., 2021](#ref-martin-brualla-2021)) plantea que los distractores generan inconvenientes en los procesamientos con NeRF porque van en contra de la naturaleza de la captura con NeRF y 3DGS que es entender a la escena como una situación estática. Ellos proponen en la publicación separar los elementos que son estáticos de los transitorios, con el fin de identificar estos distractores y luego someterlos a algún tipo de preprocesamiento donde se pueda reducir el impacto que tienen en los resultados.

La publicación “*SpotLessSplats: Ignoring Distractors in 3D Gaussian Splatting”* ([Sabour et al., 2025](#ref-sabour-2025)) plantea un pipeline que propone reducir el efecto de los distractores en procesamientos de reconstrucción que utilizan gaussian splatting. Lo que propone esta investigación es utilizar las características semánticas preentrenadas de modelos de difusión para agrupar y enmascarar distractores y de esa forma reducir el impacto que tienen en la reconstrucción.

A modo de síntesis podemos afirmar que se encontró evidencia de que la generación de un pipeline de preprocesamiento puede mejorar los resultados de cara a la reconstrucción que realizan los tres algoritmos, tanto para mejorar la calidad del dataset generando balance de blancos, mejorando el contraste de las imágenes o corrigiendo el color y el ruido, o realizando procesos más contundentes como el enmascaramiento de personas, vehículos o animales que puedan transitar cerca de la obra a registrar.

El motivo por el cual se optó por ComfyUI como herramienta para ejecutar este pipeline tiene que ver con la habilidad de este software para permitir la manipulación de grandes cantidades de imágenes y ofrecer una serie de workflows en nodos donde las responsabilidades y el impacto de cada paso del procesamiento puede ser configurado con precisión. Por otro lado este software es open source y puede correrse con modelos locales, algo alineado con otros aspectos de esta investigación: la priorización de herramientas de uso libre que puedan estar a la mano de personas con el interés de seguir expandiendo el archivo de patrimonio histórico que se propone como iniciativa.

La arquitectura de ComfyUI es a partir de nodos configurables, se pueden generar flujos de trabajo que contengan accionables específicos sobre una imagen o un grupo de ellas y luego guardar los resultados. Lo interesante de este enfoque es que el pipeline utilizado se puede exportar como json y luego cualquier usuario puede replicarlo en segundos importando el código de forma local en su software, por lo tanto sería fácil extrapolar el pipeline y reproducirlo en otras computadoras. Esta facilidad para reproducir el pipeline busca fortalecer el carácter metodológico de esta tesis donde la intención de trazar un camino, un framework, que permita entender el flujo de trabajo más recomendado para realizar reconstrucción arquitectónica.

<h3 id="cap3-3-7-2">3.7.2 Descripción del pipeline implementado</h3>

El pipeline implementado se compone de dos procesos independientes, ambos ejecutados de forma local en ComfyUI sobre el dataset DJI del Templete Central:

- Proceso 1: Limpieza de distractores

- Proceso 2: Máscara de entrenamiento para aislar el edificio de su fondo

A diferencia de los antecedentes revisados en la sección anterior, no se aplicaron ajustes de color, balance de blancos, nitidez ni exposición: las imágenes conservan los valores originales de la captura.

El primer proceso tiene como objetivo identificar y eliminar distractores que puedan afectar los resultados en etapas posteriores. El flujo incluye:

1. Identificación de personas, vehículos y aves con un modelo de detección y segmentación por instancia (YOLOv8-seg)

2. Generación de una máscara por cada objeto detectado, expandida y difuminada en sus bordes

3. Eliminación de los distractores y reconstrucción de esos píxeles con un modelo de *inpainting* (LaMa)

4. Guardado del nuevo dataset y de un registro por imagen con la cantidad de detecciones y la superficie enmascarada

El segundo proceso es más contundente y tiene como objetivo aislar la obra de arquitectura de su contexto. En este caso las imágenes no se modifican: un modelo de segmentación de fondo (RMBG-2.0) genera una máscara por fotograma que separa el edificio del resto de la escena, y esa máscara se entrega a Nerfstudio junto a la imagen original para que el entrenamiento ignore el fondo.

Lo importante de ambos procesos es que pueden generar la eliminación de piezas o componentes que en realidad son parte de la obra, y por eso los resultados se revisaron visualmente sobre fotogramas testigo antes de utilizarlos (Capítulo 5, sección 5.3).

<h3 id="cap3-3-7-3">3.7.3 Datasets generados para la experimentación</h3>

El pipeline de preprocesamiento genera dos versiones del dataset para cada sesión de captura, que serán utilizadas como variables en el diseño experimental del Capítulo 4:

**Dataset A — Sin preprocesamiento (raw):** fotogramas extraídos del video a cadencia fija, sin ningún filtrado de calidad ni corrección. Este dataset representa la línea base contra la cual se mide el impacto del preprocesamiento (hipótesis H2).

**Dataset B — Con preprocesamiento (curado):** fotogramas procesados por el pipeline de limpieza de distractores de ComfyUI. Este dataset representa la versión procesada del material de entrada: un modelo de detección (YOLOv8-seg) identifica personas, aves y vehículos en las imágenes y a través de un procesamiento de enmascaramiento son eliminados de la imagen para que otro modelo (LaMa) genere un inpainting en su lugar. 

**Dataset C — Máscara de entrenamiento:** en lugar de un dataset de imágenes nuevo, ComfyUI genera una máscara de saliencia por fotograma que se agrega a Nerfstudio (`mask_path` por frame) para que ignore el fondo durante el entrenamiento, sin modificar ningún píxel de las imágenes originales del Dataset A.

<h2 id="cap3-3-8">3.8 Posibles casos de estudio adicionales</h2>

El diseño de esta investigación contempla la posibilidad de incorporar casos de estudio adicionales a los mencionados con anterioridad con la intención de validar o enriquecer la propuesta de esta tesis. Los casos adicionales podrán poner en foco algún aspecto de esta investigación como:

1) La posibilidad de evaluar este pipeline para la reconstrucción de detalles arquitectónicos como ornamentos o fachadas.

2) La oportunidad de construir datasets a partir de registros audiovisuales obtenidos de material de acceso público.

3) El testeo de herramientas open source que permitan dar cuenta del estado del arte de la reconstrucción de geometrías a partir del uso de algoritmos de visión por computadora.

Estos casos adicionales, que se escapan del diseño de experimentación de este proyecto, buscan enriquecer el corpus académico y experimental de esta tesis y brindar un marco de conocimiento que pueda dar cuenta de la diversidad de aplicativos y casos de uso que podrían resolverse utilizando algoritmos de reconstrucción de 3D.

<h2 id="cap3-3-9">3.9 Síntesis del capítulo</h2>

Este capítulo ha presentado los distintos casos de estudio que van a abordarse en esta investigación y ha justificado su selección en función de los criterios patrimoniales, geométricos y operativos definidos. Se ha descrito el equipamiento de captura y el protocolo de relevamiento al momento de realizar los registros de las obras. Se ha detallado el pipeline de preprocesamiento implementado en ComfyUI, que constituye la variable experimental para la hipótesis H2, y se han definido los dos datasets —raw y curado— que serán utilizados como inputs en el diseño experimental del Capítulo 4.
