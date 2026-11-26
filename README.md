# 🧠 Taller de Aprendizaje Automático **No Supervisado**

Preparación local y notas: [Resumen de aprendizaje y entorno](RESUMEN_APRENDIZAJE.md).
Seguimiento del trabajo: [Registro del proyecto](PROJECT_LOG.md).

Este repositorio contiene un taller práctico de **machine learning no supervisado**: reducción de dimensionalidad (**PCA**, **t-SNE**), **clustering** (K-Means, Aglomerativo, GMM, DBSCAN) y **detección de anomalías** (Isolation Forest).

La novedad de esta versión es que el taller se divide en **dos notebooks complementarios**, cada uno con su propio dataset. La gracia está en el **contraste entre ambos**: un mismo conjunto de técnicas se comporta de forma muy distinta según el tipo de datos y según si tenemos o no una etiqueta de referencia.

---

## 🗂️ Estructura del repositorio

| Notebook | Dataset | Tipo de datos | ¿Hay etiqueta? |
|---|---|---|---|
| [`workshop-clustering-Mushrooms.ipynb`](workshop-clustering-Mushrooms.ipynb) | [`data/mushrooms.csv`](data/mushrooms.csv) | Categóricos | Sí — `class`, fuera del clustering; objetivo de la línea base supervisada |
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
**Tarjetas de crédito sigue pendiente**; estas conclusiones no cierran esa segunda parte.

---

## 💳 Parte 2 — Tarjetas de crédito (datos numéricos, *sin* etiqueta)

**Notebook:** [`workshop-clustering-creditcard.ipynb`](workshop-clustering-creditcard.ipynb) · **Dataset:** [`data/credit_card.csv`](data/credit_card.csv)
🔗 [Credit Card Dataset for Clustering (Kaggle)](https://www.kaggle.com/datasets/arjunbhasin2013/ccdata)

Comportamiento de uso de ~9.000 titulares de tarjeta durante 6 meses, con **17 variables numéricas** (saldo, compras, adelantos de efectivo, límite, pagos…).

La clave pedagógica: **aquí NO hay etiqueta**. Es aprendizaje no supervisado «de verdad»: no se puede calcular ARI porque no existe una verdad de referencia. El éxito se mide con **métricas internas** y, sobre todo, con la **interpretabilidad** de los segmentos. El objetivo es **segmentar clientes** para una estrategia de marketing.

**Qué se trabaja:**
- Carga, EDA y tratamiento de nulos (imputación con la **mediana**, más robusta en datos sesgados).
- Observación del **sesgo** típico de datos financieros (histogramas).
- **Escalado** (`StandardScaler`) — imprescindible cuando las variables tienen escalas muy distintas.
- **PCA**: varianza explicada acumulada (*scree plot*) y proyección a 2D (aquí los datos son una **nube continua**, no grupos separados).
- **Clustering**: K-Means (codo + *silhouette*), Aglomerativo (dendrograma), GMM y DBSCAN.
- Validación **sin etiqueta**: *silhouette*, *Davies-Bouldin* y *Calinski-Harabasz*.
- Visualización de los segmentos con **t-SNE**.
- **Interpretación de perfiles** (heatmap de medias por cluster) → nombrar los segmentos en términos de negocio (VIP, riesgo, poco activos…). **Este es el entregable del caso.**
- **Isolation Forest** para detectar clientes atípicos.

---

## 🧩 ¿Por qué dos datasets?

| | 🍄 Setas | 💳 Tarjetas |
|---|---|---|
| Variables | Categóricas | Numéricas |
| Preprocesado clave | One-Hot Encoding | Escalado / imputación |
| Etiqueta | Sí; fuera del clustering y objetivo de la línea base supervisada | **No** |
| Cómo se valida | ARI / NMI (vs etiqueta) | Métricas internas + interpretabilidad |
| Estructura | Subgrupos y solapamientos según la representación | Nube continua (caso por completar) |
| Distancia | Depende de representación y radio; Jaccard no es superior por defecto | Euclídea sobre datos escalados (caso por completar) |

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
