# 🧠 Taller de Aprendizaje Automático **No Supervisado**

## Estado de la entrega

- **Desarrollo de tarjetas:** `feat/creditcard-study`, desde `fd77987` (entorno común).
- **Tarjetas:** carga, separación, análisis exploratorio, preparación y PCA completados
  y comprobados; comparación K-Means y diagnóstico de semillas/remuestras con
  validación realizados; comparación con Ward/GMM y dendrograma completados.
  DBSCAN, Isolation Forest, t-SNE, perfiles y una alternativa logarítmica acotada
  completados. Cierre interpretativo documentado con distribuciones de los perfiles
  y preguntas de negocio. Se eligió explícitamente log/PCA/K-Means como referencia
  educativa y se comprobó en test sin reajuste. Estudio educativo cerrado con
  limitaciones, sin modelo operativo promovido ni más variantes.
- **Setas:** estudio terminado guardado por separado en `feat/mushrooms-eda`,
  commit `14aabd5` (estudio en `81a130d` y aclaración documental posterior).
  El notebook de setas de esta entrega de tarjetas es la plantilla
  heredada, no la versión terminada; no se mezclan sus resultados con tarjetas.
- Guía de revisión: [Resumen de aprendizaje](RESUMEN_APRENDIZAJE.md).
  Seguimiento de tarjetas: [Registro del proyecto](PROJECT_LOG.md).
- Explicación didáctica: [qué hemos aprendido, criterios y utilidad de negocio](RESUMEN_APRENDIZAJE.md#lectura-didáctica-de-los-resultados).
- Cierre: [patrones observados, límites y comprobaciones](RESUMEN_APRENDIZAJE.md#cierre-interpretativo-y-verificación).
- Comprobación final: [resultados de test y revisión sin reevaluarlo](RESUMEN_APRENDIZAJE.md#comprobación-final-en-test-y-reproducción-controlada).

Este repositorio contiene un taller práctico de **machine learning no supervisado**: reducción de dimensionalidad (**PCA**, **t-SNE**), **clustering** (K-Means, Aglomerativo, GMM, DBSCAN) y **detección de anomalías** (Isolation Forest).

La novedad de esta versión es que el taller se divide en **dos notebooks complementarios**, cada uno con su propio dataset. La gracia está en el **contraste entre ambos**: un mismo conjunto de técnicas se comporta de forma muy distinta según el tipo de datos y según si tenemos o no una etiqueta de referencia.

---

## 🗂️ Estructura del repositorio

| Notebook | Dataset | Tipo de datos | ¿Hay etiqueta? |
|---|---|---|---|
| [`workshop-clustering-Mushrooms.ipynb`](workshop-clustering-Mushrooms.ipynb) | [`data/mushrooms.csv`](data/mushrooms.csv) | Categóricos | Sí — `class` (solo para **validar**) |
| [`workshop-clustering-creditcard.ipynb`](workshop-clustering-creditcard.ipynb) | [`data/credit_card.csv`](data/credit_card.csv) | Numéricos | No — segmentación **de verdad** |

> Hay que entregar **los dos notebooks**. No son independientes: la Parte 2 da por sabido lo aprendido en la Parte 1.

---

## 🍄 Parte 1 — Setas (datos categóricos, *con* etiqueta)

**Notebook:** [`workshop-clustering-Mushrooms.ipynb`](workshop-clustering-Mushrooms.ipynb) · **Dataset:** [`data/mushrooms.csv`](data/mushrooms.csv)
🔗 [Mushroom Dataset (Kaggle)](https://www.kaggle.com/uciml/mushroom-classification) · [UCI](https://archive.ics.uci.edu/ml/datasets/Mushroom)

Cada fila es un hongo descrito con **~22 variables, todas categóricas** (forma, color, olor, etc.). La variable `class` es **binaria**: `e` (comestible) / `p` (venenoso).

La clave pedagógica: **tenemos etiqueta, pero el clustering NO la usa**. La reservamos *solo para validar* a posteriori cuánta estructura real ha recuperado el modelo sin haberla visto.

**Qué se trabaja:**
- Carga, EDA y detección de nulos encubiertos (el valor `'?'`) y de columnas constantes (`veil-type`).
- Imputación con la moda y **One-Hot Encoding** (`pd.get_dummies`).
- **PCA** y **t-SNE** para visualizar un dataset de >100 dimensiones en 2D.
- **Random Forest** como *línea base supervisada* (¿cuánta información hay realmente?) y estudio de cuántas componentes PCA bastan para mantener la precisión.
- **Clustering**: K-Means (codo + *silhouette*), Aglomerativo (con **dendrograma**), GMM y DBSCAN.
- Lección con **DBSCAN**: con datos categóricos one-hot, la **distancia importa** (euclídea vs **Jaccard**).
- Validación con etiqueta: **Adjusted Rand Index (ARI)** y **NMI**.
- **Isolation Forest** para detección de anomalías.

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

### Comprobado hasta ahora en tarjetas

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
  ni se oculta esa remuestra. Test permanece reservado; la causa requiere diagnóstico.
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
| Estructura | Consultar resultados en la rama de setas | Perfiles exploratorios dependientes de preparación; límites de estabilidad documentados |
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

1. Clona el repositorio.
2. Los datasets están en la carpeta [`data/`](data/) (`data/mushrooms.csv` y `data/credit_card.csv`); al leerlos usa esa ruta, p. ej. `pd.read_csv("data/mushrooms.csv")`.
3. Abre cada notebook (Jupyter / VS Code) y **completa las celdas marcadas con comentarios** (`# ...`). Las celdas traen pistas, no la solución.
4. Empieza por la **Parte 1 (setas)** y luego haz la **Parte 2 (tarjetas)**.

> 💡 Cada notebook termina con una sección **«Para ir más allá»** con extensiones opcionales (UMAP, HDBSCAN, reglas de asociación, ingeniería de KPIs…) para quien quiera profundizar.
