# 🧠 Taller de Aprendizaje Automático **No Supervisado**

## Autoría y uso de IA

**Autor de los estudios, análisis y adaptación:** David Lafuente —
[@davidlafuentem](https://github.com/davidlafuentem).

Trabajo desarrollado con **asistencia de inteligencia artificial mediante OpenCode**
en código, documentación, explicaciones, análisis y comprobaciones. Esta colaboración
no acredita por sí sola comprensión independiente ni experiencia de producción.

**Material de partida:** taller de
[Factoria F5](https://github.com/Factoria-F5-madrid/IA-Project-Unsupervised-ML)
y sus autores originales. Se conserva su historial y se distingue la plantilla
docente de los estudios completados en este repositorio. Los datasets mantienen
las fuentes enlazadas en cada apartado; no se les atribuye autoría propia.
El repositorio docente no declara una licencia; esta adaptación no añade una
licencia propia sobre el material ajeno ni presume permisos de redistribución
distintos de los que concedan sus titulares. Consultar las condiciones de cada fuente.

## Estado de la entrega

- **Versión conjunta:** ambos estudios reunidos para `main`, desde las ramas
  `feat/mushrooms-eda` (`14aabd5`) y `feat/creditcard-study` (`5df5e1e`),
  con entorno común `fd77987`. No existe rama `dev` en el repositorio de origen.
- **Tarjetas:** carga, separación, análisis exploratorio, preparación y PCA completados
  y comprobados; comparación K-Means y diagnóstico de semillas/remuestras con
  validación realizados; comparación con Ward/GMM y dendrograma completados.
  DBSCAN, Isolation Forest, t-SNE, perfiles y una alternativa logarítmica acotada
  completados. Cierre interpretativo documentado con distribuciones de los perfiles
  y preguntas de negocio. Se eligió explícitamente log/PCA/K-Means como referencia
  educativa y se comprobó en test sin reajuste. Estudio educativo cerrado con
  limitaciones, sin modelo operativo promovido ni más variantes.
- **Setas:** se incluye el notebook terminado, sus verificadores, pruebas,
  conclusiones y guía. Los resultados de cada dataset permanecen diferenciados.
- Guía de revisión: [Resumen de aprendizaje](RESUMEN_APRENDIZAJE.md).
  Seguimiento de ambos estudios: [Registro del proyecto](PROJECT_LOG.md).
- Lectura por caso: [guía de setas](RESUMEN_APRENDIZAJE.md#guia-setas) y
  [guía de tarjetas](RESUMEN_APRENDIZAJE.md#guia-tarjetas).
- Entrega conjunta: [procedimiento de verificación](RESUMEN_APRENDIZAJE.md#verificar-la-entrega-conjunta).
- Explicación didáctica: [qué hemos aprendido, criterios y utilidad de negocio](RESUMEN_APRENDIZAJE.md#lectura-didáctica-de-los-resultados).
- Cierre: [patrones observados, límites y comprobaciones](RESUMEN_APRENDIZAJE.md#cierre-interpretativo-y-verificación).
- Comprobación final: [resultados de test y revisión sin reevaluarlo](RESUMEN_APRENDIZAJE.md#comprobación-final-en-test-y-reproducción-controlada).

Este repositorio contiene un taller práctico de **machine learning no supervisado**: reducción de dimensionalidad (**PCA**, **t-SNE**), **clustering** (K-Means, Aglomerativo, GMM, DBSCAN) y **detección de anomalías** (Isolation Forest).

La novedad de esta versión es que el taller se divide en **dos notebooks complementarios**, cada uno con su propio dataset. La gracia está en el **contraste entre ambos**: un mismo conjunto de técnicas se comporta de forma muy distinta según el tipo de datos y según si tenemos o no una etiqueta de referencia.

---

## 🗂️ Estructura del repositorio

| Notebook | Dataset | Tipo de datos | ¿Hay etiqueta? |
|---|---|---|---|
| [`workshop-clustering-Mushrooms.ipynb`](workshop-clustering-Mushrooms.ipynb) | [`data/mushrooms.csv`](data/mushrooms.csv) | Categóricos | Sí — `class`, fuera del clustering; objetivo de la línea base supervisada |
| [`workshop-clustering-creditcard.ipynb`](workshop-clustering-creditcard.ipynb) | [`data/credit_card.csv`](data/credit_card.csv) | Numéricos | No — segmentación **de verdad** |

> Se incluyen **los dos notebooks completados**. La Parte 2 reutiliza conceptos
> explicados en la Parte 1, pero cada estudio tiene datos, preparación y resultados propios.

---

## 🍄 Parte 1 — Setas (datos categóricos, *con* etiqueta)

**Notebook:** [`workshop-clustering-Mushrooms.ipynb`](workshop-clustering-Mushrooms.ipynb) · **Dataset:** [`data/mushrooms.csv`](data/mushrooms.csv)
🔗 [Mushroom Dataset (Kaggle)](https://www.kaggle.com/uciml/mushroom-classification) · [UCI](https://archive.ics.uci.edu/ml/datasets/Mushroom)

Cada fila es un hongo descrito con **~22 variables, todas categóricas** (forma, color, olor, etc.). La variable `class` es **binaria**: `e` (comestible) / `p` (venenoso).

La clave pedagógica: **tenemos etiqueta, pero el clustering NO la usa**. La reservamos *solo para validar* a posteriori cuánta estructura real ha recuperado el modelo sin haberla visto.

**Qué se trabaja:**
- Carga, EDA y detección de nulos encubiertos (el valor `'?'`) y de columnas constantes (`veil-type`).
- Imputación con la moda y **One-Hot Encoding** (`OneHotEncoder`), aprendidos solo con entrenamiento.
- **PCA** y **t-SNE** para visualizar un dataset de >100 dimensiones en 2D.
- En PCA hablamos de **componentes PCA conservadas**: nuevas variables que combinan
  las 115 columnas one-hot, no columnas originales seleccionadas. Dos componentes
  dan dos dimensiones; diez dan diez, aunque solo dibujemos las dos primeras.
  Los ejes representan componentes y las coordenadas son los valores de cada seta
  en esos ejes. La variación retenida por diez componentes no es la del gráfico 2D
  ni un porcentaje de aciertos.
- **Random Forest** como *línea base supervisada* (¿cuánta información hay realmente?) y estudio de cuántas componentes PCA bastan para mantener la precisión.
- **Clustering**: K-Means (codo + *silhouette*), Aglomerativo (con **dendrograma**), GMM y DBSCAN.
- Estudio de **DBSCAN**: representación, radio y distancia (euclídea vs **Jaccard**), sin presuponer un ganador.
- Validación con etiqueta: **Adjusted Rand Index (ARI)** y **NMI**.
- **Isolation Forest** para detección de anomalías.

### Conclusiones verificadas del estudio de setas

**Modelo elegido para clasificar: Random Forest**, con 100 árboles, semilla 42 y
115 columnas one-hot, sin PCA. Su configuración se fijó antes de consultar test y
no se cambió para mejorar ese resultado. Entrenó con 5.443 filas.

Resultados guardados sobre las **2.681 filas de test**:

| Categoría real | Filas | Precision | Recall |
|---|---:|---:|---:|
| Comestible | 1.378 | 100 % | 100 % |
| Venenosa | 1.303 | 100 % | 100 % |

Exactitud de test: **100 %**. No se observaron venenosas reales predichas como
comestibles ni comestibles reales predichas como venenosas. Precision mide qué
proporción de las predicciones de una categoría corresponde realmente a ella;
recall, qué proporción de las filas reales de esa categoría se recupera.

**Diagnóstico de sobreajuste:** cinco divisiones internas de las 5.443 filas de
entrenamiento, con imputación y codificación ajustadas dentro de cada ronda,
obtienen 100 % de exactitud tanto en aprendizaje como en validación. No aparece
brecha en esas divisiones. No hay duplicados exactos de atributos cruzados ni
columnas idénticas a la etiqueta. Un control negativo único, con las etiquetas
del aprendizaje desordenadas, baja al **49,49 %** en la primera validación, frente
al 51,97 % de la referencia mayoritaria. Este diagnóstico no vuelve a evaluar test.

Los métodos no supervisados aportan otra información:
- **K-Means:** nueve grupos tiene la mayor silhouette entre 2 y 16 en PCA 10 y en
  one-hot 115. Eso no convierte los grupos en categorías seguras de comestibilidad.
- **Ward y GMM:** Ward ofrece separación interna parecida a K-Means; GMM no mejora
  esas métricas con la configuración examinada. No se hizo optimización equivalente
  de todos los algoritmos ni se declara un ganador universal.
- **DBSCAN:** ciertos radios sobre la muestra de 2.000 filas producen 14 grupos
  y 79 filas de ruido. Euclídea y Jaccard sobre one-hot dan las mismas particiones
  con radios correspondientes, aunque cambien sus silhouette. No se confirma que
  esos grupos sean las islas de t-SNE.
- **Isolation Forest:** señala 109 filas con un umbral exploratorio del 2 %;
  105 son realmente comestibles y cuatro venenosas. Rareza no equivale a peligro.

**Alternativa descartada:** se retiró el sistema híbrido porque no mejoró la
exactitud del mismo clasificador en validación interna y dejó 426 de 1.361 filas
para revisión. No se mantiene su código ni se presenta como mejora del modelo.
La decisión y evidencia histórica permanecen en el registro del proyecto.

**Alcance de la conclusión:** Random Forest es el modelo elegido para predecir las
categorías conocidas de este estudio, no el «ganador del clustering». No se compara
exactitud con ARI o silhouette. El EDA observó el dataset completo; la validación
interna y el test pertenecen al mismo conjunto de origen. No hay evaluación externa,
por especies independientes ni auditoría completa de todas las fugas posibles.
**Un 100 % observado no garantiza aciertos futuros ni autoriza a decidir qué setas consumir.**

Las salidas del [notebook de setas](workshop-clustering-Mushrooms.ipynb) son la fuente
de las métricas. El cálculo de validación se comparte con las pruebas en
[`scripts/mushroom_validation.py`](scripts/mushroom_validation.py).
Procedimiento: [verificar el diagnóstico y las conclusiones](RESUMEN_APRENDIZAJE.md#verificar-el-diagnóstico-y-las-conclusiones).
El estudio de tarjetas también está completado y se describe a continuación;
estas conclusiones corresponden únicamente a setas.

---

## 💳 Parte 2 — Tarjetas de crédito (datos numéricos, *sin* etiqueta)

**Notebook:** [`workshop-clustering-creditcard.ipynb`](workshop-clustering-creditcard.ipynb) · **Dataset:** [`data/credit_card.csv`](data/credit_card.csv)
🔗 [Credit Card Dataset for Clustering (Kaggle)](https://www.kaggle.com/datasets/arjunbhasin2013/ccdata)

Comportamiento de uso de ~9.000 titulares de tarjeta durante 6 meses, con **17 variables numéricas** (saldo, compras, adelantos de efectivo, límite, pagos…).

La clave pedagógica: **aquí NO hay categoría real de referencia**. No podemos calcular
precision, recall, exactitud ni ARI frente a categorías reales inexistentes. No son
cero: **no son aplicables**. Sí podremos comparar dos agrupamientos predichos mediante
ARI para estudiar estabilidad, indicando que no se comparan con una verdad conocida.
El objetivo es segmentar comportamientos para plantear hipótesis de marketing,
evaluando separación, estabilidad, tamaños y perfiles; no demostrar rentabilidad
ni riesgo financiero sin referencias adicionales.

**Qué se trabaja:**
- Carga, EDA y tratamiento de nulos (imputación con la **mediana**, más robusta en datos sesgados).
- Observación del **sesgo** típico de datos financieros (histogramas).
- **Escalado** (`StandardScaler`) — imprescindible cuando las variables tienen escalas muy distintas.
- **PCA**: varianza explicada acumulada y proyección a 2D; su estructura se describirá después de calcularla, no se presupone una nube continua.
- **Clustering**: K-Means (codo + *silhouette*), Aglomerativo (dendrograma), GMM y DBSCAN.
- Validación **sin etiqueta**: *silhouette*, *Davies-Bouldin* y *Calinski-Harabasz*.
- Visualización de los segmentos con **t-SNE**.
- **Interpretación de perfiles**: nombres basados en comportamientos observados, sin atribuir fraude, impago o rentabilidad no medidos. Las estrategias comerciales serán propuestas, no beneficios demostrados.
- **Isolation Forest** para detectar clientes atípicos.

### Evidencia del desarrollo de tarjetas

Los puntos siguientes conservan el recorrido experimental. Las decisiones y
resultados finales están en **Comprobación final: referencia fijada, sin reajuste**;
los pendientes durante etapas iniciales no significan que el estudio siga abierto.

- 8.950 filas, 17 atributos numéricos e identificadores únicos.
- Separación con semilla 42: 6.265 filas de entrenamiento, 1.342 de validación y
  1.343 de test. Gráficos y distribuciones actuales usan solo entrenamiento.
- En el CSV completo faltan 313 valores de `MINIMUM_PAYMENTS` y uno de
  `CREDIT_LIMIT`; en entrenamiento son 233 y uno, respectivamente.
- Cinco filas de entrenamiento tienen una frecuencia de anticipos superior a uno.
  El diccionario publicado de Kaggle no proporciona fórmula ni límite explícito
  para esa columna: se conserva, sin certificar que el dato sea correcto ni recortarlo.
- Un único `Pipeline` aprende mediana y StandardScaler solo con las 6.265 filas
  de entrenamiento y transforma validación/test sin reajustar. Las tres entradas
  mantienen 17 atributos y sus filas, sin ausentes; CSV y originales intactos.
- El escalado no elimina extremos: la mayor magnitud estandarizada de entrenamiento
  es aproximadamente 30,45. La sensibilidad de los modelos a escala, extremos y
  definición de frecuencias sigue pendiente de comprobar.
- PCA, ajustado solo con entrenamiento, conserva 48,01 % de la variación en dos
  componentes; las primeras siete conservan 81,06 %. Es variación de los 17 atributos
  estandarizados, no precisión ni número de grupos. Vista completa y zoom no eliminan
  filas del ajuste. No se ha adoptado automáticamente una representación para clustering.
  Hablamos de **componentes PCA conservadas**, nuevas variables que combinan las
  originales, no de columnas originales seleccionadas. Dos componentes dan dos
  dimensiones; siete dan siete. Dibujar solo las dos primeras sigue mostrando
  48,01 %, no 81,06 %. Los ejes representan componentes y las coordenadas son
  los valores de cada cliente en esos ejes.
- Comparación inicial K-Means: tres grupos obtiene la mayor silhouette entre 2 y 12,
  con 20 inicializaciones y semilla 42, en ambos espacios. Silhouette en las mismas
  1.500 filas de entrenamiento: 0,2584 (17 atributos) y 0,2895 (siete componentes).
  No son aciertos ni una prueba de superioridad de PCA en los atributos originales.
  Los modelos usan las 6.265 filas; no se ha fijado una segmentación definitiva.
- Estabilidad sobre los mismos 1.342 clientes de validación: las semillas 7 y 21
  apenas cambian las asignaciones frente a la base 42. En tres remuestras del 80 %
  del entrenamiento, reaprendiendo la preparación, una cambia mucho los grupos
  (ARI 0,1024 en atributos y 0,1045 en PCA). No se declara robusta la segmentación
  ni se oculta esa remuestra. Test permaneció reservado durante ese diagnóstico.
- Control de preparación: con las mismas remuestras y preparación fija, la muestra
  21 sigue dando ARI cercano a 0,10 frente al modelo base. Preparación fija y
  recalculada producen particiones parecidas entre sí en esa muestra (ARI 0,9898
  en atributos y 0,9942 en PCA). Recalcular no es necesario para que aparezca el
  problema; no se han identificado filas concretas responsables del cambio.
- Diagnóstico de soluciones sobre la misma remuestra 21: otras semillas y 100
  arranques mantienen ARI frente a la base cercano a 0,10. Empezar en los centros
  base recupera ARI 0,9857/0,9742, pero su inercia es aproximadamente 0,49 %/0,65 %
  mayor que la menor encontrada en cada espacio. Hay soluciones con objetivos
  cercanos y perfiles distintos; no se fuerza la base para declarar estabilidad.
- Comparación con tres grupos y mismas filas: Ward y GMM quedan por detrás de
  K-Means en las métricas internas examinadas, dentro de cada representación.
  GMM también obtiene menor silhouette en validación; Ward no tiene `predict`
  nativo. No hubo optimización ni estudio de estabilidad equivalente para todos;
  no se declara un ganador universal ni se resuelve la inestabilidad de K-Means.
  Dendrograma Ward sobre 500 clientes de entrenamiento en siete componentes PCA.
- DBSCAN sobre una muestra compartida de 2.000 clientes de entrenamiento, tres
  radios por espacio y `min_samples=10`: predominan un grupo más ruido. Los casos
  de dos grupos tienen tamaños 1.696/5 en atributos (85,05 % de cobertura) y
  1.216/12 en PCA (61,40 %). Sus métricas excluyen ruido; no se declara superioridad
  frente a modelos ajustados con todas las filas ni se interpreta ruido como fraude.
- t-SNE y PCA muestran los mismos 2.000 clientes y colores del K-Means exploratorio
  en 17 atributos: 337/274/1.389 clientes por grupo predicho. t-SNE recibe los
  17 atributos, no los grupos; el mapa muestra estructura local y mezcla en zonas
  de contacto. No confirma segmentos naturales ni corrige la inestabilidad previa.
- Perfiles originales del K-Means de 17 atributos: «anticipos elevados», «compras
  elevadas» y «menor saldo y límite». Medias, medianas, tamaños y recuentos de valores
  observados se conservan en el notebook. El heatmap usa referencias de entrenamiento
  compartidas con validación. No demuestra riesgo, fraude, rentabilidad o estabilidad;
  las propuestas comerciales son hipótesis sin campañas ni beneficios validados.
- Isolation Forest, 200 árboles y umbral exploratorio del 2 % aprendido en los
  17 atributos de entrenamiento: 126/6.265 señalados (2,0112 %), y 27/1.342 en
  validación con el mismo modelo/umbral (2,0119 %). No hay etiquetas para medir
  precisión del detector ni interpretar rareza como fraude. No se eliminan filas.
- Desarrollo, cierre interpretativo y comprobación final documentados. Referencia
  fijada antes de test: mediana → log1p en ocho importes → StandardScaler → siete
  componentes PCA → K-Means, tres grupos, 20 inicializaciones y semilla 42.
  Se reutilizaron objetos aprendidos en entrenamiento; no se reclama una auditoría
  de todas las preparaciones posibles ni que se cumpliese el criterio previo.
- Una sola alternativa: log1p en ocho atributos monetarios, después de mediana y
  antes de escala; tres grupos, mismas semillas/remuestras y cantidades de dimensiones.
  En 17 atributos, el peor ARI de remuestras mejora de 0,102438 a 0,935911; la mediana
  baja de 0,975090 a 0,949163. Silhouette de ambas asignaciones en los 17 atributos
  preparados originales de validación: 0,233889 frente a 0,115007. Hay un intercambio,
  no dominancia: no cumple los tres criterios conservadores fijados antes de ejecutar.
  La elección posterior de log/PCA fue explícita, priorizando consistencia y perfiles;
  no se presenta como cumplimiento del criterio ni se usó test para desempatar.

### Cierre interpretativo y aplicación de negocio

Se profundizó en los patrones originales y log/PCA mediante cuartiles, porcentajes
de ceros y valores positivos, con denominadores por atributo. En los 1.342 clientes
de validación de log/PCA: grupo 0, compras positivas en 95,9 % y anticipos en 10,4 %;
grupo 1, anticipos en 93,2 % y compras en 39,2 %; grupo 2, compras en 100 % y anticipos
en 37,4 %, con mayor mediana de compras y frecuencia registrada. No se confunden
estas proporciones con precisión ni grupos homogéneos. Tablas completas y rangos
de la mitad central están en **Cierre educativo** del notebook.

Los patrones abren preguntas de investigación sobre usos, preferencias y comprensión
de costes; no prueban necesidades, solvencia, fraude o rentabilidad. La pregunta de
negocio propuesta al cerrar no se presenta como objetivo específico acordado antes
de experimentar. Faltaría definir una decisión y su medida de éxito, comparar con
reglas simples y validar cualquier intervención autorizada. No hubo campañas ni
cambios a clientes. Test por sí solo no validará utilidad comercial.

El protocolo de semillas, remuestras y validación sí se ejecutó; fueron tres
entrenamientos adicionales de cada configuración, no tres test. Aprendían con
muestras distintas de 5.012 clientes de entrenamiento y se comparaban sobre los
mismos 1.342 clientes de validación. Los detalles están en la explicación didáctica.

### Comprobación final: referencia fijada, sin reajuste

Sobre los 1.343 clientes de test, log/PCA/K-Means obtuvo silhouette **0,252653**
(validación: 0,245686) y distancia cuadrada media al centro **8,421505** (8,391869).
Tamaños de test: **415 / 478 / 450**, con los perfiles generales descritos previamente.
Las métricas usan toda cada partición en el mismo espacio de siete componentes;
no son aciertos ni importes monetarios. Las huellas de los objetos entrenados
coinciden antes y después; no se reajustó ni cambió configuración según test.

Se cierra el estudio educativo con evidencia del mismo dataset, **no una solución
operativa ni utilidad comercial demostrada**. Sin evaluación temporal o externa,
campañas o modelo desplegado. El EDA inicial ya había observado información global;
no se declara que test nunca hubiera sido observado en ninguna fase.

Test ya se consultó para esa referencia y no debe usarse para elegir nuevos
ajustes. La celda está etiquetada `test-evaluation`: el verificador ordinario la
excluye y conserva sus salidas. Solo `--include-test-evaluation` la vuelve a ejecutar;
«Ejecutar todo» en VS Code también la ejecuta, por lo que no es la revisión habitual.

Procedimiento: [verificar el primer bloque](RESUMEN_APRENDIZAJE.md#verificar-el-primer-bloque).
Preparación: [verificar mediana y escalado](RESUMEN_APRENDIZAJE.md#verificar-la-preparación).
PCA: [verificar componentes y gráficos](RESUMEN_APRENDIZAJE.md#verificar-pca).
K-Means: [verificar la comparación inicial](RESUMEN_APRENDIZAJE.md#verificar-k-means-inicial).
Estabilidad: [verificar semillas y remuestras](RESUMEN_APRENDIZAJE.md#verificar-estabilidad-y-validación).
Recalculación: [verificar el control de preparación](RESUMEN_APRENDIZAJE.md#verificar-el-control-de-preparación).
Soluciones: [verificar el diagnóstico de inicializaciones](RESUMEN_APRENDIZAJE.md#verificar-soluciones-en-la-remuestra-21).
Algoritmos: [verificar Ward, GMM y dendrograma](RESUMEN_APRENDIZAJE.md#verificar-ward-gmm-y-dendrograma).
DBSCAN: [verificar radios, ruido y cobertura](RESUMEN_APRENDIZAJE.md#verificar-dbscan).
t-SNE: [verificar mapa y colores](RESUMEN_APRENDIZAJE.md#verificar-t-sne).
Perfiles: [verificar tablas y mapa de calor](RESUMEN_APRENDIZAJE.md#verificar-perfiles).
Rareza: [verificar Isolation Forest](RESUMEN_APRENDIZAJE.md#verificar-isolation-forest).
Preparación alternativa: [verificar la comparación logarítmica](RESUMEN_APRENDIZAJE.md#verificar-la-alternativa-logarítmica).
Cierre: [verificar distribuciones y conclusiones](RESUMEN_APRENDIZAJE.md#cierre-interpretativo-y-verificación).

---

## 🧩 ¿Por qué dos datasets?

| | 🍄 Setas | 💳 Tarjetas |
|---|---|---|
| Variables | Categóricas | Numéricas |
| Preprocesado clave | One-Hot Encoding | Escalado / imputación |
| Etiqueta | Sí; no entra en clustering y sí en la línea base supervisada | **No** |
| Cómo se valida | ARI / NMI (vs etiqueta) | Métricas internas + interpretabilidad |
| Estructura | Subgrupos y solapamientos según la representación | Perfiles exploratorios dependientes de preparación; límites de estabilidad documentados |
| Distancia | Depende de representación y radio; no se presume superioridad | Euclídea examinada en espacios originales preparados y reducidos; no implica superioridad universal |

**Conclusión transversal:** no hay un algoritmo ni una métrica que gane siempre. El acierto está en elegir el preprocesado, la distancia y la forma de validar **según el tipo de datos y el problema**.

---

## 🔧 Tecnologías

- Python · Pandas · NumPy
- Seaborn · Matplotlib (y opcionalmente Plotly)
- Scikit-learn: `PCA`, `TSNE`, `KMeans`, `AgglomerativeClustering`, `GaussianMixture`, `DBSCAN`, `IsolationForest`, `RandomForestClassifier` y métricas de clustering
- *(Opcional, para ir más allá)* `umap-learn`, `hdbscan`, `mlxtend`, SciPy (`linkage` / `dendrogram`)

---

## 📊 Evaluación

Se evaluarán las siguientes competencias **en ambos notebooks**:

**Competencia: Evaluar conjuntos de datos con herramientas de análisis y visualización**
- ✅ Uso y gestión de formato `.csv`
- ✅ Limpieza y preprocesado de datos
- ✅ Visualización de datos (Seaborn, Matplotlib, Plotly)
- ✅ Análisis exploratorio detallado (EDA)
- ✅ Técnicas de preprocesado (normalización, escalado, label/one-hot encoding)
- ✅ Técnicas avanzadas de limpieza (atípicos, imputación de faltantes)
- ✅ Técnicas de reducción de dimensionalidad (PCA, t-SNE)

**Competencia: Aplicar algoritmos de ML según el problema**
- ✅ Seleccionar las variables útiles y descartar las que no aportan
- ✅ Reconocer un caso de aprendizaje no supervisado
- ✅ Aplicar modelos de clustering
- ✅ Distinguir regresión / clasificación / clustering
- ✅ Separación de datos en train/test (Parte 1)
- ✅ Uso de modelos de *ensemble* (RandomForest como baseline en la Parte 1)
- ✅ Interpretación y validación de los resultados (ARI/NMI y métricas internas)

---

## 🚀 Cómo empezar

1. Clona la versión conjunta:
   ```bash
   git clone https://github.com/davidlafuentem/unsupervised-ml-mushrooms-creditcards.git
   cd unsupervised-ml-mushrooms-creditcards
   uv sync --locked --python 3.12
   ```
   Requiere Git y `uv`. Descarga código y dependencias y crea `.venv` local;
   no publica cambios ni ejecuta notebooks. Python usado en el estudio: 3.12.11.
2. Los datasets están en la carpeta [`data/`](data/) (`data/mushrooms.csv` y `data/credit_card.csv`); al leerlos usa esa ruta, p. ej. `pd.read_csv("data/mushrooms.csv")`.
3. Abre los notebooks en VS Code con el kernel `.venv/bin/python`, o inicia
   JupyterLab con `uv run --locked jupyter lab` (servidor local).
   Puedes leer sus salidas guardadas sin ejecutar nada.
4. Sigue la [verificación conjunta](RESUMEN_APRENDIZAJE.md#verificar-la-entrega-conjunta)
   para reproducir desarrollo. **No uses «Ejecutar todo» como comprobación habitual:**
   también reevaluaría test. Las extensiones opcionales no se presentan como completadas.

> 💡 Cada notebook termina con una sección **«Para ir más allá»** con extensiones opcionales (UMAP, HDBSCAN, reglas de asociación, ingeniería de KPIs…) para quien quiera profundizar.
