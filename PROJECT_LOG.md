# Registro del proyecto

## 2026-11-26 — Claridad de la explicación de PCA

- Revisión documental de notebook, README y guía: componentes como nuevas
  variables, distinción entre ejes y valores de cada seta, y entre diez dimensiones
  del modelo y dos del gráfico. No se cambian conclusiones ni resultados.
- Comprobación con huellas SHA-256 antes/después de todas las celdas de código,
  incluidas sus salidas: sin cambios; notebook válido. Sin entrenamiento ni nueva
  evaluación de test. Procedimiento de lectura añadido a la guía.
- Asistencia de IA en la revisión; cambios locales sin commit ni publicación.

## 2026-11-26 — Preparación local

- Objetivo: preparar los dos notebooks obligatorios para la entrega indicada por
  el usuario: 27 de noviembre a las 23:59.
- Repositorio docente clonado y carpeta renombrada a `Proyecto5_Clustering`.
- Entorno creado con Python 3.12.11 y `uv`; dependencias definidas en
  `pyproject.toml`, versiones resueltas en `uv.lock`.
- Comprobaciones ejecutadas: importación de librerías correcta; lectura de setas
  (8.124 filas, 23 columnas) y tarjetas (8.950 filas, 18 columnas); prueba sintética
  de StandardScaler, PCA y KMeans correcta.
- No se han ejecutado los notebooks completos ni verificado sus conclusiones.
- Guía de comprobación y aprendizaje: [RESUMEN_APRENDIZAJE.md](RESUMEN_APRENDIZAJE.md).
- Trabajo realizado con asistencia de IA. Sin commits, publicaciones ni cambios
  remotos. Rama actual: `main`; el repositorio solo ofrece `main`, sin `dev`.
- Siguiente paso: acordar el flujo de trabajo de la entrega y comenzar la carga y
  exploración de setas. No se han creado issues ni configurado automatizaciones.

## 2026-11-26 — Análisis inicial de setas

- Alcance solicitado: análisis exploratorio inicial, sin limpieza ni modelos.
- Rama local creada: `feat/mushrooms-eda`, desde `main`; se conservaron los archivos
  de preparación pendientes de commit. No se ha asignado un issue ni instalado
  automatización de Projects; no se declara ninguna transición remota.
- Completadas las celdas de carga, descripción, tipos, ausentes y categorías.
  Añadidos gráficos de frecuencias y conclusiones limitadas a lo observado.
- Hallazgos: 8.124 filas, 23 columnas categóricas; cero duplicados completos;
  2.480 desconocidos en `stalk-root`; `veil-type` constante. Categorías reales:
  4.208 comestibles y 3.916 venenosas.
- Verificación: `scripts/verify_mushrooms_eda.py --save-outputs` ejecutó el EDA
  con Python del entorno, generó el gráfico y superó 9 comprobaciones. Las
  salidas actuales sustituyen errores antiguos de la plantilla en esas celdas.
- No se modificó el dataset; el resto de los ejercicios permanece pendiente.
  Procedimiento de revisión en `RESUMEN_APRENDIZAJE.md`.
- Asistencia de IA en código, comprobaciones y explicación. Sin commits ni
  acciones remotas. Siguiente paso: preparar los datos, evitando aprender
  imputaciones del conjunto de examen de la comparación supervisada.

## 2026-11-26 — Preparación de setas

- Alcance elegido expresamente por el usuario: solo preparación de setas, con
  explicación de cada bloque; no completar modelos ni el notebook de tarjetas.
- Se conserva el trabajo local en `feat/mushrooms-eda`; solo existe `main` como
  base del repositorio, sin `dev`. No hay issue asignado ni automatización de
  Projects configurada; esa instalación queda fuera de este bloque local.
- El notebook conserva `df` y el CSV; convierte `?` en ausentes en una copia,
  separa `class` y aplica la partición original (33 %, semilla 42). Aprende las
  constantes, moda y categorías solo con entrenamiento. Se elimina `veil-type`
  y se codifican 21 atributos mediante una transformación compartida de sklearn.
- Decisión: `OneHotEncoder` en vez de `get_dummies` independientes para mantener
  el mismo vocabulario en entrenamiento y examen. Imputar con moda es una
  aproximación; no recupera el valor verdadero ni evita todos los posibles sesgos.
- Resultados ejecutados: 8.124 filas conservadas; 115 columnas binarias sin nulos;
  5.443 filas de entrenamiento y 2.681 de examen; moda de `stalk-root`: `b`.
- Verificador nuevo: `scripts/verify_mushrooms_preparation.py`; comprueba integridad,
  separación, alineación, moda/vocabulario de entrenamiento y transformación de
  ausentes y categorías nuevas sintéticas. Ejecución con `--save-outputs` correcta;
  se guardaron las salidas del EDA y la preparación, sin ejecutar PCA ni modelos.
- Correcciones durante las pruebas: se esperaba erróneamente 116 columnas, pero
  el recuento verificado es 115. La ejecución simultánea de verificadores colisionó
  en la conexión IPC de Jupyter; ambos usan ahora rutas temporales independientes.
  Repetidos en paralelo: preparación correcta y las 9 comprobaciones del EDA correctas.
- Guía y limitaciones en `RESUMEN_APRENDIZAJE.md`. El EDA ya observó todo el dataset;
  no se presenta el examen como nunca observado. La selección de modelos deberá
  evitar reutilizar examen para elegir configuraciones.
- Asistencia de IA en implementación, pruebas y explicación. Sin commits, pushes,
  PRs, instalación de automatizaciones ni otras acciones remotas. Siguiente paso
  pendiente de acuerdo: PCA; tarjetas y modelos permanecen fuera de este bloque.

## 2026-11-26 — Explicación de imputación y PCA 2D

- El usuario confirmó que la preparación se ejecutó sin errores en su sesión.
  Solicitó incorporar al notebook la explicación de imputar y calcular la moda
  solo con entrenamiento, usar el nombre «test» y continuar con el siguiente paso.
- Se añadió una explicación con los tamaños reales de los conjuntos, el orden de
  separación/aprendizaje/aplicación, el significado de `fit` y `transform` y las
  limitaciones de la imputación. Se usa «test» en el notebook y la guía actual.
- Alcance del siguiente bloque: únicamente PCA 2D y su interpretación; Random
  Forest, selección de componentes, clustering y tarjetas siguen pendientes.
  Trabajo local en `feat/mushrooms-eda`, conservando los cambios previos.
- PCA ajustado con las 5.443 filas de entrenamiento y 115 atributos, sin etiquetas
  ni test; cálculo completo, sin escalado adicional al one-hot. Los colores del
  gráfico representan categorías reales, no predicciones ni clusters.
- Resultados ejecutados: PC1 retiene 16,8674 % y PC2 12,7250 % de la variación de
  entrenamiento; total 29,5924 %. No son porcentajes de aciertos. La salida del
  notebook es la fuente del cálculo; estas cifras registran esta ejecución.
- Gráfico inspeccionado: concentraciones principalmente venenosas a la izquierda
  y mezcla de categorías reales a la derecha; no hay separación visual completa.
  Se sustituyó la conclusión optimista de la plantilla por observaciones y límites.
- El verificador de preparación admite `--include-pca`; ejecución con salidas
  guardadas correcta. Comprueba tamaño, índices, centrado, direcciones, varianza
  y generación del gráfico. CSV intacto, sin ejecutar clasificadores ni clustering.
- Guía numerada de comprobación en `RESUMEN_APRENDIZAJE.md`. Asistencia de IA en
  explicación, implementación y pruebas. Sin commits ni acciones remotas.

## 2026-11-26 — Hipótesis de clusters y corrección del estudio PCA

- El usuario preguntó por el origen del porcentaje, propuso tres grupos visuales
  y estudiar por separado la zona mezclada, y pidió reescribir la celda que falló.
- Se aclaró el cálculo: 29,5924 % de variación de entrenamiento, suma de las dos
  proporciones de `explained_variance_ratio_`; no 25,59 % ni una tasa de aciertos.
  Se añadió al notebook la fórmula y la explicación de qué mide.
- Tres grupos se reconoce como hipótesis razonable, no descartada ni validada.
  Se explican los límites de proyectar a dos dimensiones y la necesidad de probar
  agrupamientos. Un clasificador para la zona mezclada exigiría asignación de datos
  nuevos sin etiquetas y comparación del sistema completo; no se implementó.
- Error observado guardado: `KeyError: 'y'` en ejecución `[19]`, celda de estudio
  de componentes (`fc03c378`): lista `scores` vacía y gráfico dentro de un bucle
  incompleto. Se conservó el trabajo previo y se reescribió únicamente ese bloque
  y sus explicaciones relacionadas, sin completar incidentalmente la línea base
  pendiente de evaluación en test ni otros algoritmos.
- Se comparan componentes con validación interna (4.082 filas de aprendizaje,
  1.361 de validación; semilla 42, estratificación). Imputación, categorías y PCA
  se ajustan en aprendizaje interno; se entrenan bosques de 100 árboles con semilla
  42. La comparación no usa test para seleccionar componentes.
- Resultados ejecutados de esta separación: exactitud de validación 84,5702 % con
  1 componente, 92,7994 % con 2, 99,5591 % con 5 y 100 % con 10, 20, 40, 80 y 115.
  Referencia sin PCA: 100 % en la misma validación. Son resultados de una única
  separación interna; no demuestran rendimiento futuro ni seguridad alimentaria.
- Verificador ampliado con `--include-component-study`; ejecución con salidas
  guardadas correcta, gráfico generado y CSV intacto. Se documentaron los pasos
  de comprobación y el nuevo límite: detenerse antes de t-SNE.
- Rama local conservada: `feat/mushrooms-eda`. Asistencia de IA en explicación,
  código y pruebas. Sin commits, publicaciones ni otras acciones remotas.

## 2026-11-26 — Visualización t-SNE

- Continuación solicitada por el usuario; alcance comunicado: siguiente bloque
  t-SNE, sin avanzar a K-Means. Rama local conservada: `feat/mushrooms-eda`.
- Completada la celda de t-SNE y añadidas explicaciones de objetivo, configuración,
  observaciones y límites. Se reemplazó la afirmación genérica de la plantilla
  sobre mejor separación por una lectura limitada a la ejecución observada.
- Muestra aleatoria de 2.000 de las 5.443 filas de entrenamiento, semilla 42,
  elegida sin etiquetas: 1.015 comestibles y 985 venenosas. Entrada: 115 atributos
  one-hot preparados; salida: dos coordenadas por fila. Test no se utiliza.
- Configuración fijada antes de observar el mapa: perplexity 30, inicialización
  PCA, aprendizaje automático, máximo 1.000 iteraciones, euclídea, Barnes-Hut,
  ángulo 0,5, semilla 42 y un trabajo de vecinos. No se buscaron otros ajustes.
- Comparación visual sobre las mismas filas: PCA conserva el ajuste previo sobre
  entrenamiento completo; t-SNE aprende de la muestra. Gráfico inspeccionado:
  varias islas predominantemente de una categoría real, con mayor separación
  visual de colores en muchas zonas. Esto no confirma clusters, no cuantifica
  rendimiento de clasificación y no verifica estabilidad entre configuraciones.
- El verificador incorpora `--include-tsne`; ejecución con salidas guardadas
  correcta, mapa finito y alineado, gráfico generado, CSV intacto. Los bloques
  anteriores también superaron sus comprobaciones durante esta ejecución.
- Guía numerada en `RESUMEN_APRENDIZAJE.md`. Clustering y evaluación de la línea
  base en test siguen pendientes. Asistencia de IA en explicación, código y pruebas;
  sin commits, publicaciones ni acciones remotas.

## 2026-11-26 — Contraste de la hipótesis de tres grupos

- El usuario pidió aclarar las diez componentes y ejecutar autónomamente y con
  rapidez el contraste completo de tres grupos. Alcance: K-Means, no los demás
  algoritmos ni un clasificador por zonas. Se explicó la diferencia entre diez
  combinaciones PCA y tres grupos; la elección para clasificación no demuestra
  que diez componentes sean óptimas para clustering.
- Se compararon `k=2..8` en PCA 10 y one-hot 115 sobre las 5.443 filas de
  entrenamiento, sin test ni etiquetas para el ajuste. K-Means con semilla 42 y
  20 inicializaciones; silhouette sobre una muestra fija de 1.500 filas. Se muestran
  los pesos principales de cada componente y la variación retenida real.
- Con PCA y tres grupos, composición (comestibles reales, venenosas reales):
  grupo 0 (29, 1.190), grupo 1 (2.801, 556), grupo 2 (0, 867). Sin PCA:
  grupo 0 (2.800, 561), grupo 1 (30, 1.190), grupo 2 (0, 862). Los números de
  grupo son identificadores arbitrarios. La composición apoya la descripción de
  dos grupos predominantemente venenosos y uno mezclado, no decisiones de consumo.
- Silhouette con PCA: tres grupos 0,3399, ocho 0,4763; sin PCA: tres 0,1997,
  ocho 0,2717. En ambas representaciones el mayor valor probado está en ocho,
  extremo del rango: no se confirma tres como óptimo ni ocho como óptimo global.
- ARI frente a categoría real: PCA 0,4804 y one-hot 0,4778; NMI: 0,4824 y 0,4799,
  respectivamente. No son exactitud. Las semillas alternativas 7 y 21 reproducen
  las particiones de semilla 42 (ARI entre agrupamientos 1 en los cuatro casos).
  No se ha comprobado estabilidad por remuestreo ni con otros algoritmos.
- Verificador ampliado con `--include-kmeans`; ejecución correcta con salidas
  guardadas, gráficos generados, 14 ajustes y cuatro repeticiones comprobados,
  CSV intacto. Fuentes de resultados: salidas del notebook; guía de comprobación
  en `RESUMEN_APRENDIZAJE.md`. Los otros algoritmos y la evaluación de test siguen
  pendientes; no se implementó el clasificador especializado en la zona mezclada.
- Rama conservada: `feat/mushrooms-eda`. Asistencia de IA en análisis, código y
  explicación. Sin commits, publicaciones ni otras acciones remotas.

## 2026-11-26 — Ampliación de K-Means hasta 16 grupos

- Autorización del usuario: ejecutar el plan acordado de probar 2 a 16, incluido
  14, manteniendo filas, representaciones y parámetros; revisar perfiles, tamaños
  y sensibilidad a semillas. No se autorizaron otros algoritmos ni publicación.
- Rango ampliado sin cambiar las 5.443 filas de entrenamiento, muestra fija de
  1.500 para silhouette, PCA 10/one-hot 115, semilla 42 y 20 inicializaciones.
  Se preservó el contraste previo de tres grupos y se añadió un bloque de ampliación.
- Se ejecutaron 30 ajustes base y 16 repeticiones con semillas 7 y 21: tres grupos
  y los candidatos 8, 14 y el mejor del rango en cada espacio. Se muestran perfiles
  de 14 y del mejor candidato, tamaños y mezcla por categorías reales a posteriori.
- Mayor silhouette observado en nueve grupos: PCA 0,488683; one-hot 0,284714.
  Con ocho: 0,476282 y 0,271740; con catorce: 0,357392 y 0,164201. Nueve es
  candidato exploratorio, no número verdadero demostrado ni modelo promovido.
- Estabilidad de nueve frente a semillas 7 y 21: ARI 1 y 1 en PCA, 1 y 0,926607
  en one-hot. Con catorce: 0,953080 y 0,958211 en PCA; 0,754617 y 0,625814
  en one-hot. No se ha probado estabilidad por remuestreo o nuevas observaciones.
- Con 14 grupos el tamaño mínimo es 132 en ambos espacios; máximo 607 en PCA y
  595 en one-hot. Menos filas de categorías minoritarias que con ocho no significa
  mejor silhouette ni exactitud de un clasificador, que no se ha construido.
- Mapa t-SNE coloreado por asignaciones de K-Means inspeccionado: hay islas con
  varios grupos y grupos distribuidos entre islas; no hay correspondencia visual
  uno a uno. El número aproximado de islas no confirma k=14 como elección óptima.
- Verificador `--include-kmeans` actualizado al nuevo alcance y ejecutado con
  salidas guardadas: comprobaciones correctas, gráficos generados y CSV intacto.
  Test no se consulta. Guía de verificación actualizada en `RESUMEN_APRENDIZAJE.md`.
- Rama local `feat/mushrooms-eda`, cambios sin confirmar. Asistencia de IA en código,
  explicación y comprobaciones. Sin commits, publicaciones ni acciones remotas.

## 2026-11-26 — Comparación de algoritmos y distancias

- Continuación solicitada por el usuario. Alcance comunicado: comparación de
  K-Means, Aglomerativo Ward, GMM y DBSCAN, sin test ni anomalías. Se completaron
  también el dendrograma, la comparación de distancias y la visualización de apoyo.
- Tabla principal sobre 5.443 filas de entrenamiento y PCA 10: nueve grupos para
  K-Means, Ward y GMM, usando el candidato de K-Means sin presumir que sea óptimo
  para los otros. GMM: tres inicializaciones, covarianza completa, máximo 300
  iteraciones, regularización 1e-6 y semilla 42; convergencia comprobada.
- Silhouette en muestra fija de hasta 1.500 filas: K-Means 0,488683, Ward 0,488198,
  GMM 0,423490; todos cubren las 5.443 filas. ARI frente a categorías reales:
  0,269509, 0,270159 y 0,226456, respectivamente. No son exactitud ni resultados de test.
- DBSCAN PCA, mínimo diez puntos y radio de percentil 75 sin etiquetas: 89 grupos,
  811 filas de ruido, 4.632 evaluadas y 85,1001 % de cobertura; silhouette 0,344870
  sobre 1.271 posiciones retenidas de la muestra. No se compara como si cubriera
  exactamente las mismas filas que los otros modelos ni como ajuste óptimo.
- Función única `evaluar`: excluye ruido y declara cobertura; maneja todo ruido,
  un solo grupo y una fila por grupo sin inventar métricas. Soporta matrices de
  distancia para no imponer euclídea al evaluar Jaccard. Casos límite comprobados.
- Dendrograma Ward de 500 filas aleatorias, últimas 20 ramas; visualización final
  reutiliza PCA de entrenamiento y las asignaciones candidatas, sin reajustar con test.
- DBSCAN en las mismas 2.000 filas de t-SNE: tres espacios/distancias y tres radios
  por percentiles 50/75/90, calculados sin etiquetas. One-hot euclídea y Jaccard
  producen particiones idénticas, incluido ruido (ARI 1) con radios calibrados:
  percentiles 50 y 75 dan 14 grupos y 79 filas de ruido; 90 da 12 y 34, respectivamente.
  Las silhouette de las dos distancias cambian sin cambiar las asignaciones.
- Se retiraron afirmaciones no verificadas de la plantilla sobre ARI aproximado
  de 0,6 y anomalías ya encontradas. No se declara que Jaccard gane ni que los
  14 grupos confirmen islas de t-SNE. Isolation Forest sigue pendiente.
- Verificador ampliado con `--include-algorithms`, ejecución correcta con salidas
  guardadas; recursos y guía en `RESUMEN_APRENDIZAJE.md`. CSV intacto, sin evaluar
  test. Rama `feat/mushrooms-eda`; asistencia de IA en código, explicación y pruebas.
  Sin commits, publicaciones ni otras acciones remotas.

## 2026-11-26 — Isolation Forest

- Continuación solicitada; alcance comunicado: siguiente bloque de anomalías,
  sobre entrenamiento, sin test ni cambios en datos. Se completó Isolation Forest
  con explicación de objetivo, umbral y puntuaciones; no se amplió a tarjetas.
- Entrada: diez componentes PCA, 5.443 filas de entrenamiento, sin categorías reales.
  Configuración previa a observar etiquetas: 200 árboles, máximo 256 filas por árbol,
  semilla 42, un trabajo de cálculo y contaminación 0,02 como umbral exploratorio.
- Resultado ejecutado: 109 filas señaladas (2,0026 %), 105 realmente comestibles y
  4 venenosas. Respecto a cada categoría real: 3,7102 % de las 2.830 comestibles y
  0,1531 % de las 2.613 venenosas. Estas etiquetas no entrenaron el detector ni son
  referencia de anomalías; no hay una tasa de aciertos ni causalidad demostrada.
- Se conservaron todas las filas; se muestran puntuaciones, diez ejemplos a revisar
  y gráfico PCA 2D. Se aclara que el detector usa diez dimensiones y puede señalar
  filas no aisladas visualmente en el plano. Atípica no implica errónea ni venenosa.
- Verificador ampliado con `--include-anomalies`; ejecución correcta con salidas
  guardadas. Comprueba parámetros, umbral/puntuaciones, índices, recuentos y exclusión
  de test; los bloques anteriores también pasan. CSV intacto. Procedimiento y límites
  en `RESUMEN_APRENDIZAJE.md`. No se probó estabilidad ni se evaluaron anomalías reales.
- Quedan pendientes la línea base supervisada en test y el notebook de tarjetas;
  no se presenta la entrega completa como terminada. Rama local conservada:
  `feat/mushrooms-eda`. Asistencia de IA en explicación, código y pruebas.
  Sin commits, publicaciones ni acciones remotas.

## 2026-11-26 — Explicación del umbral de anomalías

- El usuario solicitó incorporar la explicación sencilla del umbral del 2 % al
  notebook y continuar. Se añadió la distinción entre porcentaje configurado y
  errores descubiertos, un ejemplo hipotético de alturas y la diferencia entre
  rareza y peligrosidad, usando los resultados ya comprobados.
- Cambio exclusivamente explicativo; no se alteran parámetros, resultados ni datos.
  Verificación documental: texto en **Detección de anomalías**, notebook válido y
  celdas de código sin cambios frente al comienzo de esta sesión. No se afirma
  haber vuelto a entrenar ni evaluado test por esta edición.
- Siguiente paso propuesto: fijar Random Forest de línea base antes de consultar
  sus resultados de test; pendiente de confirmación de configuración y evaluación.
  La preparación no se ajustará con test ni se usará su resultado para elegir ajustes.
- Asistencia de IA en redacción. Rama local `feat/mushrooms-eda`, sin commits,
  publicaciones ni acciones remotas; tarjetas permanece pendiente.

## 2026-11-26 — Línea base supervisada: evaluación autorizada en test

- Tras explicar que consultar resultados no se puede deshacer y que no se usarían
  para retocar el modelo, el usuario eligió **Evaluar la línea base**. Configuración
  fijada antes de ver métricas: Random Forest de 100 árboles, semilla 42, 115 columnas
  preparadas sin PCA y valores predeterminados restantes del entorno bloqueado.
- Ajuste local sobre 5.443 filas de entrenamiento y sus etiquetas; predicción sobre
  2.681 filas de test. Resultado ejecutado: 100 % de exactitud, 1.378 comestibles y
  1.303 venenosas correctamente predichas; cero venenosas predichas como comestibles.
  La matriz del notebook rotula categorías reales por filas y predichas por columnas.
- No se cambió configuración tras observar test. Se declara exposición previa del
  dataset completo durante EDA y que cero errores en esta muestra no garantiza
  resultados futuros ni seguridad de consumo. No se evaluó PCA 10 en test.
- La celda se etiqueta `test-evaluation`; el verificador la omite por defecto y
  conserva las salidas guardadas. Solo `--include-test-evaluation` la ejecuta; VS Code
  sí la ejecuta al pedir esa celda o «Ejecutar todo». Se documenta esta diferencia.
- Verificación: evaluación explícita ejecutada con salidas guardadas y reproducida
  con idéntica configuración y resultado. Se corrigió un mensaje final contradictorio
  del verificador que decía «sin clasificadores»; no afectó al modelo ni sus métricas.
  Verificador de anomalías completo repetido sin flag de test: correcto, celda omitida,
  sin modelo de línea base en el kernel y salidas guardadas preservadas. CSV intacto.
- Guía de revisión y reproducción en `RESUMEN_APRENDIZAJE.md`. Bloques obligatorios
  de setas implementados y comprobados por etapas; tarjetas sigue pendiente y no se
  declara completa la entrega de los dos notebooks. Rama local `feat/mushrooms-eda`.
  Asistencia de IA en explicación, código y pruebas. Sin commits ni acciones remotas.

## 2026-11-26 — Extensión educativa: clasificador con abstención

- Alcance solicitado: construir la mejora como parte de la conclusión del estudio.
  Se comunicó un prototipo local con validación de entradas, Random Forest, señal de
  rareza y abstención; no una aplicación de consumo. Se conserva la misma entrega
  de setas y su rama `feat/mushrooms-eda`, sin issues nuevos, acciones remotas ni
  configuración de automatizaciones. Tarjetas no se modifica.
- Antes de medir se fijaron controles: esquema y categorías aprendidos, rechazo de
  ausentes, umbral de apoyo 0,95 y detector con contaminación 0,02. Los umbrales son
  exploratorios y no significan probabilidad de acierto o tasa real de errores.
- Implementación única en `scripts/mushroom_hybrid.py`; notebook la importa y aporta
  las plantillas. Se centralizaron ajustes RF y anomalías en la celda de importaciones
  sin cambiar sus valores ni reevaluar test. El preprocesado se clona y aprende
  constantes, moda y categorías solo con las 4.082 filas de aprendizaje interno.
- Se reutiliza la validación de 1.361 filas del estudio de componentes; no se
  presenta como partición nueva e independiente. PCA y detector se ajustan dentro
  de aprendizaje; Random Forest clasifica en one-hot sin PCA. Las filas rechazadas
  no muestran categoría propuesta ni se eliminan del dataset.
- Resultado ejecutado: RF sin controles emite 1.361 propuestas correctas; híbrido
  emite 935 correctas y remite 426 a revisión, cobertura 68,6995 %. No hay ganancia
  de exactitud observada ni errores reales evitados demostrados. Revisiones: 424
  por ausentes en `stalk-root` y dos por apoyo insuficiente. No hay rechazos extra
  por rareza entre las entradas admitidas; se declara esa limitación.
- Cobertura por categoría real: 585/708 comestibles y 350/653 venenosas. Cero errores
  de venenosas predichas como comestibles entre las aceptadas no resuelve las
  rechazadas ni garantiza resultados futuros. Datos desconocidos se prueban con
  ejemplos sintéticos identificados, no como casos de producción.
- Trazabilidad ligera: huellas SHA-256 de CSV, módulo, lock de dependencias y
  configuración con índices en las salidas del notebook. No hay modelo desplegado,
  artefacto promovido, monitorización real ni reentrenamiento automático. Ciclo de
  vida, límites y procedimiento de verificación documentados en la guía existente.
- Pruebas: 24 unitarias correctas, con datos sintéticos y señales simuladas en
  algunas ramas; no son evaluación de precisión. La primera ejecución detectó
  falta de integración con `BaseEstimator` para `check_is_fitted`, corregida.
  La normalización se hizo explícita para evitar conversión silenciosa futura de pandas.
  Una revisión detectó huellas truncadas al mostrarlas; se corrigió la presentación
  y el verificador comprueba ahora que la huella de implementación se vea completa.
- Integración con `--include-hybrid --save-outputs` correcta: tablas y ejemplos
  guardados, modelos ajustados solo internamente y CSV intacto. Se omite la celda
  de test y se preservan sus salidas. El verificador impide combinar esta mejora
  con `--include-test-evaluation`; bloqueo cubierto por prueba automática.
- Asistencia de IA en diseño, implementación, explicaciones y comprobaciones.
  Cambios sin confirmar; sin commits, publicaciones, nuevas dependencias ni costes
  externos. Evaluación final independiente y uso real no realizados ni autorizados.

## 2026-11-26 — Diagnóstico de sobreajuste y cierre de setas

- El usuario cuestionó el resultado perfecto y la utilidad del híbrido. Se reconoció
  que el cierre anterior no incluía un diagnóstico explícito de sobreajuste. Primero
  se comprobó de forma temporal y sin modificar archivos; después el usuario pidió
  incorporarlo, retirar el híbrido y cerrar las conclusiones en notebook y README.
- Configuración original conservada: RF de 100 árboles, semilla 42, one-hot sin PCA.
  Nueva función única en `scripts/mushroom_validation.py`; notebook y pruebas la
  reutilizan. Cinco divisiones estratificadas sobre 5.443 filas de entrenamiento;
  moda y vocabulario aprendidos dentro de cada ronda, con clones de la preparación.
- Resultados reproducidos: 100 % de exactitud en aprendizaje y validación en las
  cinco rondas; brecha cero puntos porcentuales. Predicciones fuera del ajuste:
  2.830 comestibles y 2.613 venenosas acertadas; precision y recall 100 % en ambas.
  Cero duplicados exactos cruzados de atributos y ninguna columna idéntica a `class`.
- Control negativo único sobre la primera ronda: etiquetas del aprendizaje
  desordenadas, validación con etiquetas reales. Exactitud 49,4949 %, frente a
  51,9743 % de la categoría mayoritaria del aprendizaje. No es un contraste formal
  de permutaciones ni demuestra ausencia de todas las fugas posibles.
- Conclusión matizada: no se observa brecha de sobreajuste en estas divisiones
  internas. RF es el clasificador elegido para las categorías conocidas, no un
  ganador universal ni de clustering. Se declaran exposición previa en EDA, falta
  de validación externa/por grupos biológicos y ausencia de garantía de consumo.
- Retirada autorizada del prototipo: eliminados `scripts/mushroom_hybrid.py`,
  `tests/test_mushroom_hybrid.py`, sus celdas, salidas e instrucciones activas.
  Se mantiene solo la decisión de descarte por pérdida de cobertura sin mejora
  predictiva. La entrada anterior describe un experimento histórico, no código vigente.
- README y conclusiones del notebook cierran selección, métricas, contribución de
  cada técnica y límites. Se corrigió también la afirmación genérica del README
  «Jaccard > euclídea», incompatible con las particiones idénticas observadas.
- Verificación: 11 pruebas unitarias nuevas correctas; integración con
  `--include-overfit --save-outputs` correcta, gráficos y huellas guardados. Se
  preserva la celda de test sin ejecutarla; el verificador bloquea combinar ambas
  evaluaciones. CSV intacto y sin código ejecutable o salidas antiguas del híbrido.
- Procedimiento numerado en `RESUMEN_APRENDIZAJE.md`, enlazado desde README. Rama
  local `feat/mushrooms-eda`, cambios sin confirmar. Asistencia de IA en diseño,
  explicación, código y pruebas. Sin commits ni acciones remotas. Tarjetas pendiente.

## 2026-11-26 — Explicación ampliada del control negativo

- A petición del usuario se amplió el notebook con propósito, operación y límites
  del control de etiquetas desordenadas. Se añadió un ejemplo expresamente inventado
  y una tabla que distingue aprendizaje correcto, aprendizaje desordenado y referencia
  mayoritaria sobre las mismas 1.089 filas reales de validación.
- Se explica que mezclar conserva cantidades de categorías, puede dejar coincidencias
  por azar y no modifica atributos, validación, modelo original ni CSV. El 49,49 %
  representa 539 aciertos de 1.089, no recall ni evaluación nueva de test. La caída
  es evidencia de coherencia, no una auditoría completa de fugas o sobreajuste.
- Edición solo documental: no se volvieron a entrenar modelos. Se comprobó validez
  del notebook y conservación exacta de todas las celdas de código, metadatos y
  salidas mediante huella antes/después. Guía de revisión actualizada.
- Asistencia de IA en redacción; sin commits, publicaciones ni acciones remotas.

## 2026-11-26 — Guardado local y separación de entregas

- Al comenzar tarjetas, el usuario eligió separar las entregas y autorizó dos
  commits locales: entorno común y estudio de setas. No autorizó push, merge,
  apertura de PR ni cambios de configuración remota.
- Primer commit creado: `fd77987`, `chore: configure reproducible Python environment`.
  Incluye solo `.gitignore`, `.python-version`, `pyproject.toml` y `uv.lock`;
  permite reutilizar el entorno sin incorporar el estudio de setas en tarjetas.
- Se prepara el cierre de setas con el asunto
  `feat: complete mushroom study and validation`, incluyendo notebook, conclusiones,
  guía, este registro, verificadores y pruebas específicas. La guía identifica la
  versión por rama/asunto sin añadir un commit extra solo para registrar su propio hash.
- Revisión previa: índice inicialmente vacío, cambios y archivos nuevos inspeccionados,
  cachés y `.venv` excluidos. Búsqueda local de patrones de credenciales en los doce
  archivos previstos sin coincidencias; no equivale a una auditoría exhaustiva de seguridad.
  No hay hooks de commit activos ni firma configurada que añadan pasos automáticos.
- Comprobaciones repetidas: `uv lock --check --offline` correcto y `uv pip check`
  informa compatibilidad de los 108 paquetes instalados. Once pruebas unitarias
  correctas; verificador completo de setas con `--include-overfit` correcto sin
  reevaluar test; notebook válido y sin salidas de error.
- CSV de setas, CSV de tarjetas y notebook de tarjetas idénticos a sus versiones
  registradas. La revisión inicial de tarjetas fue solo de lectura: aún no hay
  implementación ni entrega de ese caso en esta rama. No se crea ni cierra ningún issue.
- Rama `feat/mushrooms-eda`, conservando `main`. Asistencia de IA en revisión y
  preparación. Las entradas anteriores con cambios sin confirmar describen su
  estado histórico; no se reescriben para aparentar commits anteriores.
