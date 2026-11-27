# Tarjetas: aprendizaje, protocolo y comprobaciones

## Lectura didáctica de los resultados

Síntesis documental añadida el 27 de noviembre de 2026, a partir de las salidas
guardadas del notebook. No añade experimentos, cambia criterios ni selecciona un
modelo final. Las celdas y tablas del notebook siguen siendo la fuente de las
cifras; esta sección explica qué permiten concluir.

### 1. Qué estamos intentando conseguir

Buscamos grupos de clientes que tengan comportamientos diferenciados, puedan
describirse mediante compras, anticipos, saldo y otros atributos, y no cambien
radicalmente al variar ligeramente los clientes utilizados para aprender.

No hay categorías reales que indiquen el «grupo correcto». Por eso no podemos
demostrar exactitud, ni que los grupos sean rentables o útiles para una campaña.
Podemos estudiar geometría, consistencia y perfiles; utilidad de negocio es otra
comprobación, no una consecuencia automática de obtener grupos.

### 2. Comparación principal: cuatro configuraciones

Todas usan K-Means con tres grupos, 20 inicializaciones y semilla base 42,
aprendido con 6.265 clientes. Las comprobaciones de remuestreo comparan asignaciones
sobre los mismos 1.342 clientes de validación. Cada remuestra contiene 5.012 filas
de entrenamiento y reaprende preparación y modelo. Semillas de muestra: 7, 21 y 42.

**Tres entrenamientos adicionales, no tres test.** Primero se aprende una base con
los 6.265 clientes de entrenamiento. Luego se aprende todo el recorrido tres veces
con distintas muestras de 5.012 clientes seleccionados de esos 6.265. Las muestras
pueden compartir clientes entre sí, pero no repiten clientes dentro de cada muestra.
En cada una se reaprenden mediana, log (cuando corresponde), StandardScaler, PCA
(cuando corresponde) y K-Means. Los tres modelos asignan grupos a los mismos
1.342 clientes de validación, que no participaron en sus ajustes. ARI compara esas
asignaciones con las de la base completa de la misma configuración.

En log + PCA + K-Means, los ARI son 0,949507 / 0,971330 / 0,958165 para semillas de
muestra 7 / 21 / 42. No son tres resultados del test reservado ni porcentajes de
aciertos; tampoco resultados de PCA aislado, sino del recorrido completo.
El test de 1.343 clientes es una partición diferente y su consulta final se registra
separadamente después de fijar la configuración, sin utilizarla para escoger ajustes.

| Preparación y representación | Peor ARI de las tres remuestras | ARI mediano |
|---|---:|---:|
| Original, 17 atributos | 0,102 | 0,975 |
| Original, 7 componentes PCA | 0,104 | 0,968 |
| Logaritmo, 17 atributos | 0,936 | 0,949 |
| Logaritmo, 7 componentes PCA | 0,950 | 0,958 |

ARI compara dos agrupamientos de los mismos clientes, sin exigir que sus números
de grupo coincidan. Uno indica particiones idénticas; cerca de cero, coincidencia
del nivel esperado por azar. No es porcentaje de aciertos. Cada preparación y
representación se compara con su propia base de entrenamiento completo; ARI alto
no demuestra que esos grupos sean los correctos ni que ambas preparaciones
encuentren a los mismos clientes.

- Original: dos remuestras mantienen bastante los grupos y una los cambia mucho.
- Añadir PCA a la original no evita esa caída.
- Logaritmo evita la caída fuerte en las tres remuestras examinadas.
- Entre las versiones log, siete componentes PCA tienen mejor peor caso y mejor
  mediana que los 17 atributos. Eso favorece investigarla si se prioriza consistencia,
  pero tres remuestras no prueban estabilidad universal.

### 3. Qué pierde la alternativa logarítmica

Logaritmo comprime importes grandes y cambia qué significa «clientes parecidos».
Para comparar las asignaciones con una referencia común, calculamos silhouette
en los 17 atributos preparados originales de los mismos clientes de validación:

| Configuración que asigna los grupos | Silhouette en la referencia común original |
|---|---:|
| Original, 17 atributos | 0,234 |
| Original, 7 componentes PCA | 0,235 |
| Logaritmo, 17 atributos | 0,115 |
| Logaritmo, 7 componentes PCA | 0,118 |

Mayor silhouette sugiere más separación respecto a la compactación de los grupos.
En esta tabla todas se calculan en el mismo espacio original: no son las silhouette
propias del espacio PCA o log, que aparecen en otras tablas con cifras diferentes.

Los grupos originales están mejor separados según esa geometría; los log son
más consistentes en las remuestras examinadas, pero separan menos en esa referencia.
No demuestra superioridad comercial de los originales: la referencia original da
más importancia a diferencias absolutas de importes que log comprime.
Separación y estabilidad son propiedades diferentes; no hay contradicción.

### 4. Cambian los perfiles, no solo las métricas

La preparación original de 17 atributos permite describir los perfiles como
anticipos elevados, compras elevadas y menor saldo/límite. Sus tamaños de
entrenamiento son 1.113 / 844 / 4.308 clientes.

Con logaritmo, los grupos cambian y quedan más equilibrados: en 17 atributos,
2.090 / 2.156 / 2.019. No trasladamos nombres ni IDs de la original a la alternativa.
Los ARI entre bases original/log en validación son 0,134717 en 17 atributos y
0,125357 en siete componentes: no son simples cambios de número de grupo.

Equilibrio de tamaños no equivale a calidad. Es necesario describir los nuevos
grupos con atributos originales, comprobar diversidad dentro de cada uno y
relacionarlos con una decisión concreta antes de proponer acciones.

### 5. Qué aportan los otros métodos

| Método | Conclusión respaldada por el alcance examinado |
|---|---|
| Ward y GMM | Con preparación original y tres grupos no mejoraron las métricas internas examinadas. No tuvieron búsqueda ni estudio de estabilidad equivalentes. |
| DBSCAN | En las configuraciones probadas predominan un grupo grande y ruido, o dos grupos muy desiguales. No apareció una alternativa claramente preferible. |
| t-SNE | Visualiza relaciones locales; no valida grupos naturales ni decide un modelo. |
| Isolation Forest | Señala rareza, una pregunta distinta de segmentar; no elige el mejor clustering ni confirma fraude. |

No repetimos estos métodos con preparación logarítmica. Por tanto, no está
demostrado que logaritmo + PCA + K-Means venza a todas sus posibles alternativas.

### Aclaración: el criterio previo no se cumplió

El criterio conservador se fijó para la referencia de 17 atributos y exigía las
tres condiciones simultáneamente, no solo mejorar un resumen de ARI:

| Condición previa | Original → log, 17 atributos | ¿Se cumple? |
|---|---|---|
| Mejorar el peor ARI de remuestras | 0,102438 → 0,935911 | Sí |
| No empeorar la mediana de ARI | 0,975090 → 0,949163 | No |
| No empeorar silhouette común de validación | 0,233889 → 0,115007 | No |

Los tres ARI ordenados, redondeados, son 0,102 / 0,975 / 0,982 en la original y
0,936 / 0,949 / 0,960 en log. La original tiene dos valores muy altos y una caída
grande; log tiene tres valores altos y más próximos. Así se entiende que mejore
el peor caso pero baje el valor central. No es contradicción ni exactitud.
Las condiciones eran conjuntas: mejorar una no compensa
automáticamente incumplir otras. La versión log/PCA muestra el mismo intercambio
en los resúmenes examinados, pero no era la referencia formal del criterio inicial.

Ese criterio era una regla conservadora de sustitución que preservaba la geometría
original, no una ley universal ni un criterio de rentabilidad. Elegir ahora estabilidad
como prioridad distinta requeriría una decisión explícita, documentada como tal;
no sería honesto afirmar retrospectivamente que la alternativa cumplió lo anterior.
No se fija esa nueva prioridad ni se selecciona modelo final en esta explicación.

### Aclaración: cambiar perfiles puede cambiar la respuesta de negocio

Log no falsifica los originales, pero sí cambia el peso de sus diferencias en la
comparación entre clientes. Ejemplo ilustrativo inventado, en unidades monetarias:
pasar de 200 a 400 y de 10.000 a 20.000 son duplicaciones. Log1p representa esas
duplicaciones con diferencias parecidas, aunque sus diferencias absolutas sean
200 y 10.000. Esto puede ayudar a estudiar hábitos relativos, pero ocultar una
distinción relevante si el objetivo depende de importes absolutos.

El cambio de perfiles no demuestra por sí solo una distorsión dañina o una mejora.
Para saberlo necesitamos la pregunta de negocio. Si importan costes o exposición
monetaria, comprimir importes puede quitar peso a diferencias importantes. Si se
buscan patrones de uso, una compresión puede resultar razonable, pero no queda
validada automáticamente por ARI alto. PCA también puede omitir diferencias de
baja varianza que sean importantes para el negocio; conservar 84,55 % de variación
no demuestra conservar todo lo útil.

### Aclaración: agrupar no equivale a resolver un problema de negocio

Sí estudiamos descriptivamente los grupos: tamaños, medias, medianas, recuentos
observados y heatmaps de entrenamiento/validación, también medianas de la alternativa
log. Eso permite proponer patrones como predominio de anticipos o compras. Falta
demostrar que esos patrones justifican una decisión útil; encontrar grupos no basta.

Cadena de trabajo propuesta, no ejecutada como operación de negocio:

1. Definir una pregunta concreta: qué decisión se quiere mejorar, para quién y
   con qué medida de resultado. El objetivo general de marketing del dataset no
   especifica por sí solo una decisión ni una métrica comercial aceptada.
2. Describir los perfiles en atributos originales y su diversidad interna. Por
   ejemplo, estudiar frecuencia, presencia de compras y anticipos, importes y
   evolución temporal si existen datos; medias/medianas no muestran toda la diversidad.
3. Formular una hipótesis comprobable y revisarla con negocio y clientes cuando
   esté autorizado. «Usa anticipos» no implica «necesita un préstamo» ni impago.
4. Comparar la segmentación con una alternativa sencilla, como reglas descriptivas
   explícitas: clustering debe justificar complejidad adicional, no añadirse por estética.
5. Solo con autorización y datos adecuados, validar la intervención y sus efectos,
   costes y riesgos. Una prueba comparativa con grupo de control puede evaluar una
   acción; silhouette o test del clustering no demuestran beneficios de esa acción.

Ejemplo ilustrativo, no resultado de este proyecto: si el negocio quiere mejorar
la comprensión de los costes de anticipos, estos grupos podrían ayudar a proponer
qué necesidades investigar. Harían falta información de costes, investigación
de necesidades y una medida como comprensión del producto, no solo importes.
No se dispone de esa validación, ni se envían comunicaciones o cambian condiciones.
La segmentación puede resultar innecesaria si reglas simples resuelven igual la tarea.

El ejercicio demuestra exploración, preparación, comparación y diagnóstico de
limitaciones. La aplicación comercial es una hipótesis pendiente. Una conclusión
válida es no adoptar un modelo, o mantenerlo como referencia educativa. Test solo
comprobará una configuración fijada; no elegirá la pregunta comercial ni validará
por sí solo causalidad, utilidad, solvencia o rentabilidad.

### Verificar esta síntesis documental

1. En `feat/creditcard-study`, con el notebook y la guía locales, abrir esta sección
   y **Resultado de la única alternativa: mejora y contrapartida** del notebook.
   Solo lectura: no ejecutar celdas ni comandos de entrenamiento, no consultar test.
2. Contrastar las cuatro filas de ARI y silhouette común con las salidas guardadas.
   Verificar que ARI usa validación y referencia propia, y que la silhouette de la
   tabla usa el mismo espacio original. Las cifras se redondean a tres decimales.
3. Leer el criterio previo: debe distinguir mejora del peor caso y caída de la
   mediana; no puede afirmar cumplimiento de las tres condiciones ni selección final.
4. Comprobar que las aplicaciones comerciales se identifican como ejemplos o
   propuestas no ejecutadas, no como beneficios medidos. Si hay contradicciones,
   comunicar la frase y tabla afectadas; no recalcular test para resolverlas.

## Protocolo de la única alternativa de preparación

Decisión previa a su ejecución: comparar mediana → log1p de los ocho importes
definidos en `LOG_AMOUNT_COLUMNS` → StandardScaler contra la preparación original.
No se cambian filas, particiones, tres grupos, 20 inicializaciones ni semillas.
Se mantienen siete componentes PCA en la versión reducida, sin volver a buscar
un porcentaje de variación. Cada remuestra reaprende toda la preparación.

Criterio conservador para sustituir la referencia de 17 atributos: mejorar el
mínimo ARI de las tres remuestras, no empeorar la mediana y no empeorar silhouette
de validación en los 17 atributos preparados originales. En caso de intercambio
entre objetivos, no elegir automáticamente ni probar más variantes. Esto prioriza
la geometría original como referencia, no prueba superioridad comercial universal.
Test no participa. Este apartado registra el criterio previo; el notebook contiene
el detalle del contrato y los resultados, documentados después sin cambiar el criterio.

## Versión y alcance

- Desarrollo: `feat/creditcard-study`, desde `fd77987`. La revisión exacta de la
  entrega se identifica con `git log -1 --oneline`. El entorno compartido procede
  del commit base; no se copiaron
  resultados ni código del estudio de setas.
- Setas queda en `feat/mushrooms-eda`, commit `81a130d`. El notebook de setas en
  esta rama sigue siendo la plantilla original y no representa aquella entrega.
- Entorno disponible: `.venv`, Python 3.12 y dependencias definidas por `pyproject.toml`
  y `uv.lock`. No se han añadido dependencias, servicios ni costes externos.
- Estado: completados carga, separación, EDA, imputación, escalado, PCA y comparación
  inicial K-Means de entrenamiento y diagnóstico de semillas/remuestras con validación.
  Comparación Ward/GMM y dendrograma completados. Una alternativa logarítmica
  acotada completada, con resultado mixto; cierre interpretativo completado.
  Referencia log/PCA/K-Means elegida explícitamente y comprobación final en test
  completada sin reajuste. Estudio educativo cerrado, sin modelo operativo promovido.
  Isolation Forest, sensibilidad inicial DBSCAN
  y mapa t-SNE completados sobre una muestra de entrenamiento; perfiles descriptivos
  completados sobre entrenamiento y validación.
  Test se aplicó a una única referencia fijada antes de su resultado. No ajusta
  preparación, PCA o K-Means ni se usa para elegir variantes. Otras configuraciones
  y el detector no se evaluaron en test; su celda queda excluida de revisión ordinaria.

## Objetivo y métricas que sí tienen sentido

Buscamos perfiles de comportamiento entre clientes. El CSV no contiene una categoría
real como «fraude/no fraude» o «segmento correcto». Por ello **precision, recall y
exactitud no son aplicables**, no cero ni pendientes de calcular a partir de grupos
inventados. ARI frente a categorías reales tampoco es calculable. ARI entre dos
particiones predichas sí podrá medir estabilidad; no será precisión del modelo.

Demasiados pocos grupos pueden mezclar perfiles distintos; demasiados pueden
fragmentar el conjunto en segmentos pequeños e inestables. No hay un diagnóstico
supervisado equivalente al de setas ni garantía de ausencia de underfitting/overfitting.
Contrastaremos geometría, estabilidad, tamaños y significado de los perfiles.

Protocolo previsto, escrito en el notebook antes de entrenar:

1. K-Means: empezar con 2 a 12 grupos, 20 inicializaciones y semilla 42. Comparar
   silhouette en muestra fija, Davies–Bouldin, Calinski–Harabasz y tamaños. Inercia
   decreciente por sí sola no decide el número de grupos.
2. Repetir semillas 7 y 21 y remuestras de entrenamiento. Comparar asignaciones
   sobre filas comunes; cuando haya predicción nativa, usar una referencia común
   de validación. Identificar qué particiones compara cada ARI.
3. Ajustar mediana, escalado y cualquier PCA solo con entrenamiento. Para K-Means
   y GMM, revisar asignaciones de validación sin volver a ajustar allí. Si se
   comparan distancias a centros, usar el mismo espacio y medidas por fila.
4. Aglomerativo y DBSCAN no ofrecen predicción nativa equivalente en scikit-learn:
   declarar ese límite y definir comparación por muestras compartidas sin inventar
   etiquetas. En DBSCAN, mostrar ruido y cobertura junto a cualquier métrica.
5. Interpretar perfiles sin dar por ciertos riesgo crediticio, rentabilidad o fraude.
   Nombres descriptivos y propuestas comerciales no son resultados financieros validados.
6. Reservar test para una comprobación final, tras fijar configuración y acordar su
   evaluación. No elegir ajustes repitiendo esa evaluación. La revisión inicial
   global ya observó conteos, ausentes y rangos; no se declara que nunca se observó
   ningún dato de esa partición.

Este es un plan de comprobación, no resultados obtenidos. Antes de cada bloque se
concretará el contrato de comparación y sus límites; no se añaden métricas decorativas.

## Primeros hallazgos y dudas abiertas

- Dataset completo: 8.950 filas, 18 columnas, identificadores únicos y cero duplicados
  completos. Se excluye `CUST_ID` como atributo de modelos, no como dato de trazabilidad.
- Separación aleatoria, semilla 42, aproximadamente 70/15/15: entrenamiento 6.265,
  validación 1.342 y test 1.343. Las gráficas y distribuciones del EDA usan entrenamiento.
- Ausentes originales: CSV completo, 313 en `MINIMUM_PAYMENTS` y uno en `CREDIT_LIMIT`;
  entrenamiento, 233 y uno. Se conservan en los originales; la copia preparada los
  imputa como se documenta después. No se convierten ceros en ausentes.
- Entrenamiento no tiene constantes, duplicados exactos de atributos, infinitos o
  valores negativos. Estas comprobaciones no prueban toda la calidad semántica.
- Hay importes concentrados en valores pequeños y colas largas. Los intervalos de
  histogramas no representan valores individuales; la primera barra no significa
  todos ceros. Mediana y percentiles ayudan a leer lo que oculta la escala lineal.
- Cinco filas de entrenamiento tienen `CASH_ADVANCE_FREQUENCY > 1`; máximo 1,166667.
  La revisión global inicial había visto 1,5. No confundimos poblaciones ni recortamos:
  el diccionario publicado de Kaggle describe frecuencia sin fórmula o límite
  explícito para esa columna. No certifica esos valores ni permite declararlos errores.
- La divisa de los importes y unidad de `TENURE` no se presentan como confirmadas.
  Los títulos indican unidades monetarias del dataset, sin inventar euros o dólares.

Preguntas críticas para los próximos bloques: ¿la mediana oculta ausencia informativa?
¿StandardScaler sigue dejando dominar los extremos? ¿los grupos dependen de pocas
filas o de una escala concreta? ¿el nombre de un perfil implica más de lo que miden
sus atributos? Estas preguntas se contrastarán sin prometer respuestas de antemano.

## Verificar el primer bloque

1. Versión: `feat/creditcard-study`, base `fd77987` y cambios locales de esta entrega.
   Requisitos: notebook de tarjetas, `data/credit_card.csv`, `.venv`, `pyproject.toml`,
   `uv.lock` y `scripts/verify_creditcard_eda.py`. No requiere modelos o servicios externos.
2. Desde la terminal de VS Code, en esta carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py
   ```
   Lee el CSV y ejecuta solo carga, separación y EDA en un kernel temporal del Python
   del entorno. Consume CPU/memoria local; no guarda el notebook, no modifica CSV ni
   envía información fuera. No ajusta transformaciones ni modelos y no evalúa test.
3. Esperado y comprobado: mensaje `OK`, particiones 6.265/1.342/1.343, columnas y tipos
   correctos, ausentes y frecuencias preservados, identificadores disjuntos y gráficos
   generados. Se comprueba que no haya llamadas a `fit`, `fit_transform` o `fit_predict`
   en el bloque, ni estimadores instanciados. El CSV permanece idéntico byte a byte.
4. Abrir `workshop-clustering-creditcard.ipynb`, seleccionar el kernel `.venv` y revisar
   las salidas hasta **Hallazgos del primer bloque**. Si se quiere reproducir en la
   sesión interactiva, ejecutar desde el principio hasta ese apartado y detenerse
   antes de **Preparación compartida: mediana y escalado**. La celda anterior de
   tratamiento de nulos remite a esa definición única; el modo EDA no la ejecuta.
5. Para regenerar salidas guardadas, añadir `--save-outputs` al comando; esa opción
   sí modifica el notebook local. No crea commits ni publica nada. Los bloques
   posteriores están pendientes: no usar «Ejecutar todo» como prueba de taller terminado.
6. Si falla, conservar el error y revisar rama, archivos y entorno. No recortar
   frecuencias ni eliminar filas para hacer pasar las comprobaciones. Ejecutar una
   comprobación no autoriza publicación, aprobación, merge ni cambios financieros.

## Preparación compartida: resultados y límites

- Fuente única: celda **Preparación compartida: mediana y escalado** del notebook.
  `preprocessor` es un `Pipeline` con `SimpleImputer(strategy='median')` seguido de
  `StandardScaler`. No hay versiones alternativas para las distintas particiones.
- Ajuste exclusivo sobre `df_train[FEATURE_COLUMNS]`: 6.265 filas y 17 atributos.
  `CUST_ID` permanece como trazabilidad en originales, no como atributo numérico.
- Medianas observadas: `CREDIT_LIMIT` 3.000 y `MINIMUM_PAYMENTS` 311,094615, en las
  unidades monetarias del dataset. Son medianas de entrenamiento; no valores reales
  recuperados ni estadísticas calculadas con validación/test.
- Tras imputar, el escalado resta la media aprendida y divide por su desviación.
  El valor resultante no tiene unidades monetarias; un negativo indica estar bajo
  la media, no que el importe original fuera negativo. Se comprueba la convención
  de desviación de StandardScaler con `ddof=0`.
- `X_train`, `X_validation` y `X_test` tienen 6.265/1.342/1.343 filas y 17 atributos,
  con índices conservados y sin ausentes o infinitos. `X` es alias solo de entrenamiento
  para evitar que los ejercicios de la plantilla ajusten modelos con todas las filas.
  `df` y las tres particiones originales conservan valores, ceros y ausentes.
- Se transforma test sin aprender de él ni calcular métricas de modelos. No se
  fuerzan media cero o desviación uno en validación/test: no son conjuntos de ajuste.
- La mayor magnitud estandarizada observada en entrenamiento es 30,4480. Estandarizar
  no recorta extremos, no garantiza normalidad ni valida datos. No se elimina ninguna
  fila por superar tres desviaciones. Su efecto sobre segmentos aún no se ha medido.
- Fuente semántica consultada: [diccionario de Kaggle](https://www.kaggle.com/datasets/arjunbhasin2013/ccdata),
  que describe `CASH_ADVANCE_FREQUENCY` sin fórmula ni intervalo explícito para esa
  variable. Se conserva sin recortar; no se interpreta como proporción garantizada.
  Queda pendiente sensibilidad con/sin esa variable en desarrollo antes de adoptar
  un modelo. No se utilizará test para resolver esa elección.
- Mediana y escala son una referencia, no una preparación óptima demostrada. La
  mediana puede ocultar información de ausencia y la escala puede influir en qué
  clientes aparecen cerca; esos efectos se revisarán con los modelos posteriores.

### Verificar la preparación

1. Misma rama, entorno y recursos del EDA. En la terminal de VS Code, desde esta
   carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-preparation
   ```
   Ejecuta el EDA y la celda real de preparación en un kernel temporal. Consume CPU
   y memoria locales, lee el CSV y transforma las tres particiones. No guarda el
   notebook, no modifica el CSV, no envía información fuera y no evalúa modelos en test.
2. Esperado y comprobado: mensajes `OK`, dimensiones 6.265/1.342/1.343 por 17, cero
   ausentes, medias/desviaciones de entrenamiento aproximadamente 0/1. Se comprueba
   mediana y parámetros contra entrenamiento, conservación de valores observados,
   índices, transformación inversa y ausencia de ajuste en validación/test.
3. Hay una prueba sintética con un ausente y un límite de crédito de 1.000.000.000:
   se transforma sin cambiar los parámetros aprendidos. Es una comprobación técnica,
   no un cliente real, un valor validado o evidencia de generalización de un modelo.
4. En VS Code, revisar **Preparación compartida: mediana y escalado** y sus tablas
   guardadas. Para cargar variables en tu sesión, ejecutar desde el principio hasta
   ese bloque incluido y detenerse antes de **PCA**. No ejecutar todo el notebook.
5. `--save-outputs` regenera salidas y sí modifica el notebook local. Si falla,
   conservar el error y revisar entorno/rama/archivos; no recortar frecuencias o
   eliminar filas para hacer pasar los controles. No implica permiso para publicar.

## PCA: reducción para explorar, no clasificación

- Fuente única: celdas de **PCA** del notebook. `PCA(svd_solver='full')` aprende
  todas las direcciones exclusivamente con las 6.265 filas de `X_train` y sus 17
  atributos. Las dos componentes PCA conservadas para el gráfico son las primeras
  dos columnas de esa misma transformación; no se reajusta un segundo modelo para dibujar.
  Las componentes son nuevas variables, no atributos originales seleccionados.
  Los ejes representan componentes; las coordenadas son los valores de cada cliente
  en esos ejes. Siete componentes dan siete dimensiones: dibujar solo las dos primeras
  sigue mostrando 48,0068 % de variación, no el 81,0633 % de las siete.
- Referencia fijada antes de medir: retener al menos 80 % de la variación. Se
  alcanzó con siete componentes, que conservan 81,0633 %. Son combinaciones de los
  17 atributos, no siete columnas originales ni siete grupos. La regla no demuestra
  que esa representación sea óptima para segmentación.
- PC1 conserva 27,5427 % y PC2 20,4641 %; total 48,0068 % de variación del espacio
  preparado de entrenamiento. No es exactitud ni proporción de clientes bien clasificados.
  El plano omite aproximadamente 51,99 %; sumar porcentajes redondeados por separado
  puede dar una diferencia de 0,01 puntos porcentuales respecto a la suma sin redondear.
- Se muestran pesos de mayor magnitud para leer ejes, no causalidad ni importancias
  de un clasificador. No usamos etiquetas, validación ni test al ajustar PCA.
- Inspección realizada: concentración central, extensiones y puntos alejados, sin
  islas claramente separadas en este plano. No demuestra ausencia de grupos en
  otras direcciones ni una nube continua universal en los 17 atributos.
- Dos vistas de las mismas coordenadas: completa, 6.265 filas; zoom central con
  límites en percentiles 1 y 99 de cada eje, con 6.021 puntos dentro del rectángulo.
  No se eliminan los otros 244 del ajuste ni se reduce su influencia mediante ese zoom.
- `X` sigue siendo alias de los 17 atributos preparados de entrenamiento. Clustering
  queda pendiente; la representación completa y la reducida deberán contrastarse
  con el mismo cuidado sobre geometría, estabilidad y capacidad de asignación.

### Verificar PCA

Revisión solo del texto (sin ejecutar modelos): en `feat/creditcard-study`, abrir
**PCA** del notebook y el apartado PCA del README. Comprobar que dos/siete son
componentes nuevas, que los ejes y los valores de cada cliente se distinguen, y
que el plano conserva 48,01 %, no 81,06 %. Esta lectura no modifica archivos ni
evalúa test. Si el texto contradice esos puntos, detenerse y comunicar la frase.

1. Misma rama `feat/creditcard-study`, entorno y recursos del bloque anterior.
   Desde la carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-pca
   ```
   Ejecuta EDA, preparación y PCA en un kernel temporal, usando CPU/memoria local.
   No guarda el notebook ni modifica el CSV; no envía datos fuera ni ejecuta clustering.
   No ajusta PCA sobre validación/test ni calcula métricas de modelos en test.
2. Esperado y comprobado: mensajes `OK`, tabla de 17 componentes, siete como mínimo
   para 80 %, dos gráficos de varianza y dos vistas del plano. La proyección completa
   mide `(6265, 17)` y la visualización `(6265, 2)`, con índices conservados.
   Se verifican ajuste en entrenamiento, finitud, direcciones perpendiculares,
   reconstrucción con todas las componentes, cálculo de varianza y cruce del umbral.
3. Abrir **PCA** en VS Code y revisar tabla, ejes y explicación guardados. Para cargar
   variables en la sesión, ejecutar desde el inicio hasta la segunda celda PCA,
   incluida. Detenerse antes de **Clustering: ¿cuántos segmentos? Codo + Silhouette**.
4. `--save-outputs` sí regenera el notebook local. Si falla o se observan cifras
   distintas, conservar la salida y revisar datos/entorno antes de continuar; no
   ajustar componentes buscando una separación estética ni usar test para elegirlas.

## Estabilidad y validación de K-Means

- Fuente única: `validate_stability` en `scripts/creditcard_clustering.py`, llamada
  desde el notebook. Parte de los candidatos de tres grupos en ambos espacios.
  La preparación original se clona, no se redefine con otra implementación.
- Dos semillas alternativas de K-Means (7 y 21), manteniendo entrenamiento completo
  y preparación fija. ARI frente a la base 42, sobre los mismos 1.342 clientes de
  validación: 1 en atributos y aproximadamente 0,9975 en PCA. Los grupos se mantienen
  frente a estas inicializaciones; los números de grupo no se comparan literalmente.
- Tres remuestras de 5.012 filas (80 % de 6.265, sin reemplazo), semillas 7, 21 y 42.
  Se reaprenden mediana, escala y PCA dentro de cada remuestra. Se mantienen tres
  grupos, siete componentes PCA y semilla 42 de K-Means. No se adapta la cantidad
  de componentes para volver a cruzar el 80 % en cada muestra: se evalúa el mismo
  contrato de representación. Validación nunca entra en esos ajustes.
- Resultado de remuestreo: ARI entre 0,9684 y 0,9823 con las muestras 7 y 42, pero
  0,102438 (atributos) y 0,104451 (PCA) con la muestra 21. En esa muestra el grupo
  menor de validación tiene 36/37 clientes frente a 190/194 de la base.
  La muestra desfavorable se conserva. No se ha identificado su causa; no demuestra
  que sea culpa de una variable concreta. Esta es sensibilidad conjunta a filas y
  preparación aprendida, no un efecto aislado de cada factor.
- Validación base completa: silhouette 0,233889 en atributos y 0,269138 en PCA.
  No se compara su diferencia con la silhouette de la muestra de entrenamiento
  como una brecha exacta de sobreajuste. Distancia cuadrada media al centro asignado:
  atributos, 12,506699 en ajuste y 12,663985 en validación; PCA, 9,324384 y 9,201828.
  Estas magnitudes corresponden a espacios preparados, no importes monetarios.
- Perfiles: medianas de las 17 columnas originales por grupo base y partición,
  omitiendo ausentes en esta descripción, más conteos y porcentajes. Aproximadamente
  69 % de filas queda en el grupo mayor en ambas particiones. Los IDs no equivalen
  entre representaciones. Los perfiles no validan fraude, riesgo o rentabilidad.
- Decisión: no promover modelo final ni evaluar test. Separar en el próximo
  diagnóstico preparación fija frente a reaprendida y revisar sensibilidad a
  extremos. No hay umbral universal de ARI acordado ni intervalo de confianza;
  tres muestras y dos semillas alternativas son comprobaciones limitadas.

### Verificar estabilidad y validación

1. Rama `feat/creditcard-study`, cambios locales, y recursos del apartado K-Means.
   En la raíz del proyecto ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-stability
   ```
   Ejecuta hasta semillas/remuestras y perfiles, con CPU/memoria locales. Lee los
   CSV; no modifica el notebook salvo con `--save-outputs`, no envía información,
   no evalúa modelos en test ni ejecuta otros algoritmos. No autoriza publicación.
2. Esperado: 12 filas de diagnóstico (seis por representación), incluyendo base,
   dos semillas y tres remuestras. Se verifican separación de índices, 5.012 filas
   por remuestra, mediana y escala aprendidas en ellas, número de componentes,
   predicciones de validación, ARI, distancias y perfiles contra los objetos reales.
   Estas comprobaciones pasaron; no son prueba de estabilidad favorable.
3. Abrir **Resultado inicial de K-Means y selección final pendiente** y
   **Qué demuestra y qué no demuestra esta validación** en el notebook. Leer las
   tablas guardadas sin ejecutar celdas. Debe quedar visible la remuestra 21 con
   ARI cercano a 0,10; no eliminarla para mejorar el resumen.
4. Si falla, conservar el mensaje y revisar rama, entorno y fuentes. Detenerse
   antes de **Comparativa de algoritmos**; no ejecutar todo ni abrir test.

## Control: preparación fija frente a recalculada

- Fuente única: `compare_preparation` en `scripts/creditcard_clustering.py`.
  Reutiliza los índices y el orden de las tres remuestras de 5.012 filas. Ajusta
  seis modelos nuevos con preparación fija y reutiliza los seis con preparación
  reaprendida, sin redefinir ni recalcular estos últimos. Tres grupos, 20
  inicializaciones y semilla 42 de K-Means en todos los casos.
- La preparación fija procede del entrenamiento completo. Este control no es una
  evaluación de un recorrido aprendido exclusivamente con el 80 %: la preparación
  ya conoce el otro 20 % de entrenamiento. Validación queda fuera de todo ajuste.
- Todos los ARI comparan particiones predichas de los mismos 1.342 clientes de
  validación: fija frente a base, recalculada frente a base y fija frente a
  recalculada. Ninguno mide clasificación ni usa categorías reales.
- Semilla de muestra 21: ARI fija/base 0,103312 en atributos y 0,106080 en PCA;
  recalculada/base 0,102438 y 0,104451. ARI fija/recalculada 0,989810 y 0,994178.
  El grupo menor de validación contiene 37/39 filas con preparación fija y 36/37
  con la recalculada. El cambio persiste sin reaprender la preparación.
- Las otras dos remuestras con preparación fija obtienen ARI/base de 0,948268 a
  0,958809. No se demuestra que una preparación sea universalmente más estable.
- Conclusión: recalcular mediana/escala/PCA no es necesario para observar la caída.
  No se aíslan variables responsables ni se descarta sensibilidad de la optimización
  de K-Means al cambiar las filas. La misma semilla no implica los mismos centros
  efectivos en dos espacios. No se interpreta esto como prueba causal universal.
- Próximo diagnóstico propuesto: examinar soluciones/perfiles e inicializaciones
  adicionales de la remuestra 21. No promover un modelo final ni abrir test.

### Verificar el control de preparación

1. Rama `feat/creditcard-study`, cambios locales; mismos recursos del diagnóstico
   de estabilidad. Desde la raíz del proyecto ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-sensitivity
   ```
   Ejecuta cálculos locales hasta este control, incluidos los bloques anteriores.
   No guarda el notebook sin `--save-outputs`; no altera el CSV, envía datos,
   evalúa test ni ejecuta otros algoritmos. No implica publicación o aprobación.
2. Esperado y comprobado: seis filas en la tabla de control, tres por representación.
   Verifica mismos índices y orden por remuestra, exclusión de validación/test del
   ajuste, parámetros, predicciones, inercia y los tres ARI contra modelos reales.
3. En el notebook leer **¿El cambio viene de la muestra o de recalcular la
   preparación?** y **Resultado del control de recalculación**, sin ejecutar celdas.
   Debe conservarse visible el ARI bajo de la muestra 21 en ambas preparaciones.
4. Si falla, conservar la salida y revisar entorno/versión; no eliminar muestras
   desfavorables ni abrir test. Detenerse antes de **Comparativa de algoritmos**.

## Soluciones de K-Means en la remuestra 21

- Implementación única: `diagnose_subsample` en `scripts/creditcard_clustering.py`.
  Mismas 5.012 filas y orden de la remuestra 21, preparación fija, tres grupos;
  cada inercia se compara solo dentro del mismo espacio. Diez variantes en total
  (cinco por espacio), de las cuales ocho son ajustes nuevos y dos reutilizados.
- Variantes: original de 20 arranques/semilla 42; 20 arranques con semillas 7 y 21;
  100 arranques/semilla 42; un arranque desde los centros base. Se guardan todos
  los resultados, sin elegir por parecido a la base ni por una métrica de test.
- Semillas alternativas y 100 arranques: ARI de validación/base cercano a 0,10
  en ambos espacios. Centros base: ARI 0,985682 en atributos y 0,974243 en PCA.
- Inercia por fila del arranque desde centros base: 13,077475 en atributos y
  9,757531 en PCA. Menor encontrada entre las variantes: 13,013730 y 9,694256.
  La solución similar a la base tiene un objetivo aproximadamente 0,49 % y 0,65 %
  mayor, respectivamente. No se ha probado que ninguna sea el mínimo global.
- Se conservaron cruces de grupos base/variante sobre validación y medianas de
  los 17 atributos originales, sin convertir esos grupos en categorías reales.
  En el ajuste original de la muestra, el grupo menor tiene mediana de compras
  7.479,95; desde centros base aparece un grupo con mediana de anticipos de
  3.080,639 (atributos) o 3.118,05 (PCA). Son unidades monetarias no identificadas
  del dataset; no una estimación de beneficio o pérdida, ni causa demostrada.
- Interpretación: hay soluciones distintas con objetivos cercanos en esa muestra.
  Más arranques no resuelve la discrepancia con la base; forzar sus centros no
  permite declarar robustez. Este diagnóstico se eligió tras observar la muestra
  desfavorable y no estima su frecuencia en todas las muestras posibles.
- Cierre de este diagnóstico: mantener K-Means como resultado exploratorio y
  proponer continuar con la comparación de algoritmos prevista. La sensibilidad
  a extremos/otras preparaciones sigue abierta; no se reclama como completada.
  No fijar una configuración definitiva ni evaluar test en esta fase.

### Verificar soluciones en la remuestra 21

1. Rama `feat/creditcard-study`, cambios locales; entorno, datos y scripts de los
   apartados anteriores. Desde la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-solutions
   ```
   Ejecuta hasta este diagnóstico con CPU/memoria locales; no modifica el CSV,
   envía datos ni evalúa test. No guarda el notebook salvo con `--save-outputs`.
   No ejecuta otros algoritmos ni autoriza publicación o selección final.
2. Esperado y comprobado: diez filas en la tabla, mismas 5.012 filas por variante,
   configuración e inicialización verificadas, predicciones/ARI/inercia recalculados
   contra objetos reales y perfiles comprobados contra los originales de validación.
3. Leer **Soluciones alternativas en la remuestra 21** y **Resultado: dos soluciones
   distintas con objetivos cercanos** del notebook. Revisar tablas de recuentos y
   medianas guardadas sin ejecutar celdas. No comparar números de grupo literalmente.
4. Si falla, conservar salida y revisar entorno/versión. No borrar el resultado de
   ARI bajo ni cambiar centros buscando reproducir una conclusión. Detenerse antes
   de **Comparativa de algoritmos**; no ejecutar todo el notebook.

## Comparación K-Means, Ward y GMM

- Fuente única: `compare_algorithms` en `scripts/creditcard_clustering.py`.
  Seis modelos en total: tres algoritmos por espacio, 17 atributos y siete
  componentes PCA. Todos usan las mismas 6.265 filas y tres grupos; los modelos
  K-Means se reutilizan. Preparación aprendida previamente solo en entrenamiento.
- Ward aglomerativo euclídeo; GMM con covarianza completa, cinco inicializaciones,
  semilla 42, regularización `1e-6` y máximo 300 iteraciones. GMM converge en 20
  iteraciones en atributos y 30 en PCA. Convergencia no implica grupos verdaderos.
- Entrenamiento: silhouette en las mismas 1.500 filas; otras métricas y tamaños
  sobre todo entrenamiento. Valores de silhouette (K-Means/Ward/GMM):
  atributos, 0,258428/0,161992/0,118879; PCA, 0,289524/0,213808/0,116810.
  Davies–Bouldin y Calinski–Harabasz también favorecen K-Means dentro de cada espacio.
- Validación de las mismas 1.342 filas sin reajustar: silhouette K-Means/GMM
  0,233889/0,107316 en atributos y 0,269138/0,106661 en PCA. Ward no tiene
  predicción nativa: no se inventa una evaluación equivalente fuera del ajuste.
- ARI compara particiones predichas de entrenamiento con K-Means, no con categorías
  reales: Ward, 0,357830 en atributos y 0,296527 en PCA; GMM, 0,114804 y 0,157661.
  Parecido a K-Means no es criterio de calidad ni exactitud.
- Dendrograma: muestra aleatoria de 500 clientes de entrenamiento, semilla 42,
  siete componentes PCA, enlace Ward, visualización truncada a últimas 20 ramas.
  Línea ilustrativa para tres ramas, comprobada contra el árbol. No representa
  necesariamente la partición del ajuste completo ni elige el número óptimo.
- Límites: sin optimización equivalente ni estudio de estabilidad de Ward/GMM.
  Sus métricas no mejoran las de K-Means aquí, pero eso no resuelve la inestabilidad
  de K-Means. Ningún modelo definitivo promovido. Siguiente bloque previsto: DBSCAN,
  con cobertura y ruido, sin abrir test hasta cerrar decisiones.

### Verificar Ward, GMM y dendrograma

1. Rama `feat/creditcard-study`, cambios locales; requiere notebook, CSV, `.venv`,
   `pyproject.toml`, `uv.lock` y los scripts de tarjetas. Desde la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-algorithms
   ```
   Ejecuta todos los bloques hasta el dendrograma; usa CPU/memoria locales, incluido
   el cálculo jerárquico de distancias. No modifica CSV, envía datos, ejecuta DBSCAN
   ni evalúa test. No guarda notebook salvo con `--save-outputs`, que sí lo modifica.
2. Esperado y comprobado: seis filas de comparación, cuatro de validación, dos
   diagnósticos de convergencia y árbol de 499 uniones sobre 500 filas. Se verifican
   métricas contra modelos reales, exclusión de validación/test del muestreo del
   árbol, tres ramas a la altura ilustrativa y ausencia de predict de Ward.
3. Leer **Comparativa de algoritmos**, **Dendrograma** y **Qué muestra esta comparación
   de algoritmos** en el notebook. Las tablas y gráfico están guardados; leerlos no
   ejecuta modelos. Detenerse antes de **DBSCAN**.
4. Si falla, conservar el error y revisar recursos/entorno/versión. No cambiar grupos
   ni eliminar filas para forzar puntuaciones; no ejecutar todo ni abrir test.
   Estas comprobaciones no autorizan publicación ni una selección automática.

## DBSCAN: sensibilidad inicial a radio y representación

- Fuente única: `compare_dbscan` en `scripts/creditcard_clustering.py`.
  Misma muestra de 2.000 filas sin reemplazo, semilla 42, en 17 atributos y siete
  componentes PCA. Preparación original ajustada en entrenamiento completo;
  no se aprende de validación/test ni se reajusta preparación con la muestra.
- Euclídea, `min_samples=10`; radios fijados por percentiles 50, 75 y 90 de la
  distancia al décimo punto contando el propio. Seis modelos en total. Radios
  observados en atributos: 1,359735/2,003305/2,898008; en PCA: 0,955214/1,453592/2,113890.
  No se usa el mismo radio numérico en espacios distintos ni se selecciona con etiquetas.
- Atributos: grupos 1/2/1 y ruido 761/299/96 al aumentar el radio; cobertura
  61,95/85,05/95,20 %. El caso de dos grupos tiene tamaños 1.696 y 5, silhouette
  sin ruido 0,332446, Davies–Bouldin 0,695444 y Calinski–Harabasz 15,660158.
- PCA: grupos 2/1/1 y ruido 772/309/99; cobertura 61,40/84,55/95,05 %. El caso de
  dos grupos tiene tamaños 1.216 y 12, silhouette sin ruido 0,349242,
  Davies–Bouldin 0,719947 y Calinski–Harabasz 37,809377.
- Todas las métricas usan las filas sin ruido de la muestra, sin submuestreo extra.
  Cuando hay un solo grupo quedan sin valor (`NaN`); no se convierten en cero.
  Las filas retenidas cambian entre configuraciones: no se ignora cobertura.
  No se comparan estos ajustes sobre 2.000 filas como si fueran los anteriores
  sobre 6.265 ni se declara superioridad por una silhouette mayor.
- Núcleos y borde se muestran por separado. `min_samples` exige vecindad local
  de un núcleo, no un mínimo garantizado de miembros finales por grupo: algunos
  puntos de borde pueden estar junto a núcleos de grupos distintos y su asignación
  depende del recorrido. No se interpreta el ruido como error, fraude o impago.
- Límites: tres radios, una sola muestra, una distancia y un `min_samples`. Sin
  estabilidad entre muestras, predict nativo ni evaluación de validación/test.
  No se encontró evidencia suficiente de segmentación por densidad útil/robusta
  en estas configuraciones; no se demuestra imposibilidad con otros ajustes.

### Verificar DBSCAN

1. Rama `feat/creditcard-study`, cambios locales; mismos recursos y entorno de
   los bloques previos. Desde la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-dbscan
   ```
   Ejecuta hasta DBSCAN con CPU/memoria locales; lee el CSV, no envía datos ni
   evalúa modelos en test. No modifica CSV ni notebook, salvo el notebook si se
   añade `--save-outputs`. No ejecuta t-SNE/anomalías ni autoriza publicación.
2. Esperado y comprobado: seis filas con los grupos/coberturas anteriores y curvas
   de distancias. Controles de la misma muestra, separación de validación/test,
   radios contra vecinos reales, ruido/cobertura, núcleos y borde, y métricas
   recalculadas exclusivamente sin ruido. Las métricas deben ser `NaN` con un grupo.
3. Abrir **DBSCAN: ¿hay clusters de densidad aquí?** y **Qué encontramos con DBSCAN**
   en el notebook, revisar tablas y curvas guardadas sin ejecutar celdas. Confirmar
   que los grupos pequeños y filas excluidas del cálculo no desaparecen del resumen.
4. Si falla, conservar el error y revisar entorno/versión. No eliminar ruido ni
   ajustar parámetros para forzar una conclusión. Detenerse antes de t-SNE.

## t-SNE: mapa local de clientes, no un clasificador

- Fuente única: `project_tsne` en `scripts/creditcard_clustering.py`. Recibe solo
  una tabla preparada, sin etiquetas. Reutilizamos los índices y orden de los
  2.000 clientes de entrenamiento de DBSCAN; entrada `(2000, 17)`, salida `(2000, 2)`.
- Dos dimensiones, perplexity 30, inicialización PCA, tasa de aprendizaje automática,
  máximo 1.000 iteraciones, semilla 42 y cálculo limitado a un hilo. La inicialización
  PCA es un punto de partida, no reducción previa de la entrada a dos columnas.
  No se probaron ajustes buscando islas más atractivas.
- Colores añadidos después: grupos predichos del K-Means sobre los 17 atributos,
  tres grupos, semilla 42, ajustado en 6.265 filas. Recuentos de la muestra: grupo
  0 azul, 337; grupo 1 naranja, 274; grupo 2 verde, 1.389. No son categorías reales.
  El panel PCA usa las mismas filas, colores y primeras dos componentes existentes.
- Inspección visual realizada: azul principalmente arriba, naranja hacia la derecha,
  verde extendido en varias zonas, con mezcla local en fronteras. Esa orientación
  describe esta ejecución; no implica ejes con significado físico ni una puntuación.
- No interpretamos distancias entre islas lejanas, sus tamaños o huecos como
  densidades/distancias fiables en el espacio original. Un grupo K-Means puede
  aparecer en varias zonas. PCA conserva variación; t-SNE busca vecindad local:
  no son objetivos idénticos y t-SNE no tiene porcentaje de varianza explicada.
- Límites: una sola configuración, muestra y semilla, sin estudio de estabilidad
  del mapa. No se calcula silhouette sobre t-SNE ni se agrupa en él. La versión
  usada no ofrece `transform` para ubicar clientes nuevos directamente. No cambia
  modelos, valida grupos naturales ni resuelve la inestabilidad de K-Means.
- Pendiente inmediato: interpretación final de perfiles en atributos originales,
  no nombres de negocio deducidos de posiciones o colores del mapa.

### Verificar t-SNE

1. Rama `feat/creditcard-study`, cambios locales; entorno y recursos de los bloques
   anteriores. Desde la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-tsne
   ```
   Ejecuta los bloques hasta el mapa, con CPU/memoria locales. No modifica CSV,
   envía datos, evalúa test ni ejecuta anomalías. No guarda el notebook salvo con
   `--save-outputs`, que sí regenera sus salidas. No implica selección ni publicación.
2. Esperado y comprobado: dimensiones `(2000, 17)` y `(2000, 2)`, índices idénticos
   a DBSCAN, exclusión de validación/test, valores finitos y configuración prevista.
   Los colores coinciden con predicciones del K-Means existente y suman 2.000 filas;
   el panel PCA reutiliza las mismas observaciones. No es prueba de calidad del mapa.
3. Abrir **Visualización de los segmentos (t-SNE)** y **Qué muestra el mapa t-SNE
   ejecutado** en el notebook; revisar el gráfico guardado sin ejecutar celdas.
   Confirmar que los colores se describen como grupos predichos, no reales.
4. Si falla o el mapa cambia, conservar la salida y revisar entorno/versión, sin
   buscar una imagen predeterminada ni evaluar test. Detenerse antes de
   **Interpretación de los segmentos**; no ejecutar todo el notebook.

## Perfiles: descripción de actividad, no riesgo ni rentabilidad

- Fuente de las cifras: tablas guardadas del notebook, sección **Interpretación de
  los segmentos**. Medianas y tamaños reutilizados de `kmeans_profiles` y
  `kmeans_profile_sizes`; medias y recuentos observados calculados por
  `profile_means` en `scripts/creditcard_clustering.py`. No se vuelve a ajustar
  ningún modelo en este bloque ni se modifica `df` añadiéndole grupos.
- Para ambos K-Means exploratorios se describen los 17 atributos originales,
  entrenamiento y validación por separado. Validación recibe las predicciones
  existentes. Se omiten ausentes en las estadísticas y se muestra el número de
  valores que contribuye por atributo. La preparación del modelo sigue intacta.
- Heatmap: media de cada atributo por grupo, centrada y dividida por la desviación
  `ddof=0` de las tres medias de entrenamiento. Grupos igualmente ponderados; no
  es la media de todos los clientes ni el StandardScaler del modelo. Divisor uno
  si las medias coinciden. Validación usa las mismas referencias de entrenamiento;
  escala visual −2/+2, saturación fuera de ese rango, valores completos en tablas.
- Nombres descriptivos de la versión de 17 atributos: grupo 0 «anticipos elevados»;
  grupo 1 «compras elevadas»; grupo 2 «menor saldo y límite». La tabla del notebook
  conserva cantidades, porcentajes y medianas que los respaldan. No son etiquetas
  verdaderas ni umbrales de decisión individual. IDs no equivalen entre espacios.
- La inspección del heatmap muestra patrones generales similares entre entrenamiento
  y validación, sin demostrar estabilidad al remuestrear. Se conserva la evidencia
  desfavorable anterior. El promedio no es un cliente típico; leer también medianas
  y no interpretar una mediana cero como ausencia de actividad de todos los clientes.
- Hipótesis comerciales solo para revisión: necesidades/costes de anticipos,
  preferencias de compras y diversidad de uso. Sin campañas, contactos ni cambios
  de productos/condiciones; sin evaluación de beneficios. No se infiere fraude,
  impago, solvencia o rentabilidad VIP. Privacidad y autorización serían requisitos
  previos a cualquier acción, no satisfechos por este estudio.

### Verificar perfiles

1. Rama `feat/creditcard-study`, cambios locales; recursos y entorno de los bloques
   anteriores. En la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-profiles
   ```
   Reproduce los bloques hasta perfiles con cálculo local. El bloque de perfiles
   no reajusta modelos; los anteriores sí se reproducen. No cambia CSV, envía datos,
   evalúa test ni ejecuta anomalías. Solo guarda notebook con `--save-outputs`.
2. Esperado y comprobado: cuatro tablas de medias, medianas y recuentos (dos espacios
   por dos particiones), tamaños y cuatro heatmaps de `(3, 17)`. Se contrastan
   estadísticas con originales, recuentos de ausentes y referencias de entrenamiento
   reutilizadas en validación. No es una validación de utilidad comercial.
3. Leer **Interpretación de los segmentos** y **Perfiles observados y nombres
   descriptivos** del notebook; revisar las tablas y heatmaps guardados sin ejecutar.
   Cada nombre debe estar respaldado por atributos, no por posiciones de t-SNE.
4. Si falla o hay contradicciones, conservar el error y revisar rama/entorno antes
   de interpretar resultados. No rellenar los originales ni eliminar extremos para
   forzar perfiles. Detenerse antes de **Detección de anomalías**. No autoriza
   publicación, campañas, límites de crédito ni otras decisiones sobre clientes.

## Isolation Forest: rareza sin etiquetas de anomalía

- Fuente única: `detect_unusual` en `scripts/creditcard_clustering.py`. 200 árboles,
  máximo 256 filas por árbol, semilla 42 y `contamination=0.02`, fijado antes del
  cálculo como umbral exploratorio. Entrada: 17 atributos preparados de las 6.265
  filas de entrenamiento; sin identificadores, grupos, validación ni test al ajustar.
- Validación: mismo modelo y umbral, sin recalibración ni objetivo de señalar un
  2 %. Resultados: 126/6.265 en entrenamiento (2,011173 %) y 27/1.342 en validación
  (2,011923 %). La similitud de proporciones no mide exactitud ni prueba calibración.
- `score_samples`: menor indica más rareza; `decision_function` resta `offset_`;
  `predict=-1` cuando la decisión es negativa. No son probabilidades. No existen
  etiquetas de anomalía/fraude para calcular precision, recall o exactitud.
- Se conservan puntuaciones por índice, tabla de recuentos, medianas originales
  de señalados/no señalados y cinco ejemplos de entrenamiento de menor puntuación.
  Medianas descriptivas omiten ausentes originales, sin reemplazarlos en el CSV.
  Entre señalados/no señalados, mediana de compras 8.420,705/341,37 y de límite
  11.500/3.000: unidades monetarias del dataset, no causa de cada señal individual.
- Gráfico de entrenamiento en PCA 2D ya existente. El detector trabaja en 17
  atributos: cercanía visual en dos no descarta rareza en el espacio completo.
  No se borran, corrigen ni reclasifican registros; sin avisos o cambios a clientes.
- Límites: sin umbral operativo validado, estabilidad del detector ni confirmación
  de errores. Rareza no significa fraude/impago; no señalado no significa seguro.
- Cierre pendiente: fijar una configuración de referencia y acordar evaluación
  final en test antes de ejecutarla. No se requiere estabilidad perfecta ni una
  métrica favorable, sino no cambiar decisiones después mirando test. Sensibilidad
  a extremos/otras preparaciones no completada; no se presenta como verificada.

### Verificar Isolation Forest

1. Rama `feat/creditcard-study`, cambios locales; mismos recursos/entorno de los
   bloques anteriores. Desde la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-isolation
   ```
   Reproduce desarrollo hasta el detector con CPU/memoria locales. Lee CSV; no lo
   modifica, no envía datos ni evalúa modelos en test. Solo regenera el notebook
   con `--save-outputs`. No ejecuta acciones sobre clientes ni autoriza publicación.
2. Esperado y comprobado: 200 árboles, entrada 17 atributos, umbral igual al percentil
   2 de puntuaciones de entrenamiento, recuentos anteriores. Se contrastan índices,
   scores/decisiones/predicciones, umbral, perfiles y ejemplos con los objetos reales.
   Pasar estos controles no demuestra que los señalados sean anomalías verdaderas.
3. Abrir **Detección de anomalías (Isolation Forest)** y **Resultado de la detección
   de rareza** del notebook. Leer tablas, ejemplos y gráfico guardados, sin ejecutar
   celdas. Debe quedar explícito que el 2 % fue elegido, no descubierto como fraude.
4. Si falla, conservar el error y revisar entorno/versión, sin eliminar filas ni
   variar umbrales buscando una lista deseada. No abrir test sin cerrar primero
   la configuración y acordar su comprobación final.

## Resultado de la alternativa logarítmica acotada

- Fuentes únicas en `scripts/creditcard_clustering.py`: `LOG_AMOUNT_COLUMNS`
  define ocho atributos monetarios; `log_amounts` aplica log1p solo en esas posiciones;
  `fit_log_reference` clona la preparación original e inserta el paso después de
  imputar y antes de escalar. No se redefine mediana/StandardScaler en paralelo.
- Frecuencias, conteos y `TENURE` no se log-transforman. No se eliminan filas ni
  recortan valores, incluidos los registros de frecuencia >1. Los originales
  conservan sus valores y ausentes; perfiles se leen en unidades originales.
- Comparación de 17 atributos y siete componentes, tres grupos, 20 arranques,
  mismas semillas y remuestras de 5.012 filas. Se reutiliza `validate_stability`,
  identificando explícitamente qué espacio recibe PCA. No se vuelve a buscar k
  ni número de componentes, no se prueban otras alternativas de preparación.
- Cada ARI se calcula en los mismos 1.342 clientes de validación respecto a la base
  propia de la preparación/representación. Resumen en `summarize_log_comparison`:

  | Representación | Preparación | ARI mínimo de tres remuestras | ARI mediano | Silhouette en 17 atributos originales preparados de validación |
  |---|---|---:|---:|---:|
  | 17 atributos | Original | 0,102438 | 0,975090 | 0,233889 |
  | 17 atributos | Log | 0,935911 | 0,949163 | 0,115007 |
  | 7 componentes | Original | 0,104451 | 0,968441 | 0,234843 |
  | 7 componentes | Log | 0,949507 | 0,958165 | 0,118177 |

- La mejora del peor caso no prueba estabilidad universal ni atribuye la caída
  previa a un cliente o variable concreta. La mediana baja ligeramente y cambia
  la geometría. La silhouette propia log es 0,207174/0,245686: no se confunde con
  la columna común ni se declara superioridad por comparar espacios distintos.
- ARI entre bases original/log: 0,134717 en 17 atributos y 0,125357 en siete
  componentes. Perfiles y tamaños son diferentes. En log/17, entrenamiento tiene
  2.090/2.156/2.019 filas y validación 478/436/428; equilibrio no garantiza calidad.
  Las medianas originales de todos los atributos están guardadas en el notebook,
  sin trasladar automáticamente los nombres de la versión original.
- Siete componentes log conservan 84,546937 % de variación de entrenamiento de
  su propio espacio. No se compara ese porcentaje como acierto o mayor información
  comercial respecto al 81,0633 % de la preparación original.
- Criterio previo: mejora peor ARI, sí; conserva mediana, no; conserva silhouette
  común, no. No se sustituye automáticamente la referencia ni se amplía la búsqueda.
  El criterio prioriza geometría original; fallarlo no prueba que log sea una
  representación comercialmente peor. Elegir estabilidad con otra geometría sería
  una nueva decisión explícita, no el cumplimiento del criterio anterior.
- Ward/GMM/DBSCAN, visualizaciones y detector anteriores no se reentrenan con log;
  sus resultados siguen perteneciendo a la preparación original. No se implica
  un estudio completo alternativo ni una auditoría de todas las preparaciones.
- Pendiente: elegir explícitamente una referencia y fijarla antes de comprobar
  test. No usar test para desempatar ni modificar la configuración mirando su resultado.

### Verificar la alternativa logarítmica

1. Rama `feat/creditcard-study`, cambios locales; requiere notebook, CSV, `.venv`,
   `pyproject.toml`, `uv.lock` y scripts de tarjetas. En la raíz ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-log-preparation
   ```
   Reproduce desarrollo original y la única alternativa con CPU/memoria locales.
   Lee CSV, no lo modifica ni envía datos. No evalúa modelos en test. Sin guardar
   notebook salvo con `--save-outputs`, que sí regenera salidas. No implica promoción,
   publicación ni acciones sobre clientes.
2. Esperado y comprobado: 12 filas de estabilidad alternativa y cuatro de resumen;
   min/medianas y silhouette común de la tabla anterior. Se comprueban mismos índices
   y orden de remuestras, ajustes solo en entrenamiento, medianas/escalas por muestra,
   predicciones/ARI, perfiles y referencia común. Prueba sintética: cero se conserva,
   log solo cambia ocho atributos, entrada intacta y negativos rechazados.
3. Abrir **Comparación acotada: una alternativa de preparación** y **Resultado de la
   única alternativa: mejora y contrapartida** en el notebook. Leer tablas guardadas
   sin ejecutar celdas. Deben constar tanto mejora del peor caso como dos criterios
   no cumplidos, sin declarar un ganador universal o sustituir perfiles originales.
4. Si falla, conservar el mensaje y revisar entorno/versión. No cambiar criterios,
   eliminar remuestras o probar variantes adicionales para forzar una mejora.
   Detenerse antes de evaluar test; la decisión final sigue pendiente.

## Cierre interpretativo y verificación

Actualización del 27 de noviembre de 2026. El notebook contiene **Cierre interpretativo:
de grupos a patrones y preguntas** y **Cierre educativo: qué hicimos, qué encontramos
y qué falta**. Este apartado registra el cierre de interpretación; la comprobación
final autorizada posteriormente está en el apartado siguiente, sin promoción
operativa. Se preservan la explicación didáctica y sus criterios sin redefinir
retrospectivamente qué debía cumplirse. Los pendientes de test descritos en bloques
previos identifican su estado durante desarrollo, no el estado actual del estudio.

### Qué se añadió al estudio de perfiles

- Fuente única: `describe_patterns` en `scripts/creditcard_clustering.py`.
  Usa atributos originales y asignaciones ya obtenidas; no ajusta modelos.
  Compara original/17 con log/PCA siete, entrenamiento y validación por separado.
- Por grupo y por cada uno de los 17 atributos: clientes, observados, ausentes,
  P25, mediana, P75 y porcentajes de ceros/positivos. Los porcentajes usan los
  valores observados de ese atributo como denominador. P25–P75 es el intervalo
  de la mitad central, no un intervalo de confianza. Las tablas completas quedan
  en `closure_patterns`; la salida muestra cinco atributos relevantes para lectura.
- Los resultados de validación log/PCA respaldan los nombres descriptivos del
  cierre: saldo bajo/compras registradas, predominio de anticipos y compras más
  elevadas/frecuentes. Las proporciones se refieren a miembros de cada grupo,
  no a porcentaje del dataset ni a aciertos. Los IDs no equivalen entre versiones.
- Se observa diversidad interna: en el grupo 2 log/PCA, 37,4 % tiene anticipos
  positivos pese al predominio de compras. No se confunde mediana cero de anticipos
  con ausencia en todos. Los rangos y proporciones son evidencia descriptiva, no
  necesidades ni causas. Patrones generales se parecen entre entrenamiento y
  validación, sin evaluación temporal o externa.

### Qué se concluye y qué preguntas quedan

- Log mejora el peor remuestreo, pero no domina todas las métricas; el criterio
  conservador previo no se cumplió. No se elige un ganador universal ni se fuerza
  una referencia estable cambiando el criterio sin decisión explícita.
- Cambiar geometría cambia perfiles: puede revelar hábitos o quitar importancia
  a importes relevantes. Para juzgarlo falta una decisión de negocio concreta.
  No se infiere utilidad comercial a partir de estabilidad, silhouette o varianza.
- Pregunta propuesta al cerrar: si los patrones pueden orientar investigación de
  necesidades sobre compras/anticipos. No es un objetivo específico acordado antes
  de experimentar. Las observaciones abren preguntas sobre contexto, preferencias
  y comprensión de costes; no justifican ofrecer crédito ni cambiar condiciones.
- La cadena de aplicación propuesta es pregunta medible → patrones interpretados
  → hipótesis → comparación con reglas simples → intervención evaluada con
  autorización. No se ejecutó esa intervención ni se midieron beneficios/costes.
- Limitaciones explícitas: tres remuestras, una alternativa de preparación, sin
  validación temporal/externa o comercial; otros algoritmos solo con preparación
  original. Test se registra separadamente a continuación. No hay empaquetado, despliegue, campañas, alertas
  ni reentrenamiento automático. No se reclaman capacidades de producción.
- La evaluación final se realizó después de acordar configuración fija y continuar
  con autorización del usuario. No se necesita ocultar limitaciones u obtener un
  resultado favorable; sus resultados no se usan para cambiar la configuración.

### Procedimiento de revisión del cierre

1. Versión: `feat/creditcard-study`, base `fd77987` y cambios locales. Recursos:
   notebook de tarjetas, `data/credit_card.csv`, `.venv`, `pyproject.toml`, `uv.lock`,
   `scripts/creditcard_clustering.py` y `scripts/verify_creditcard_eda.py`.
2. Primero solo lectura: abrir las dos secciones de cierre del notebook y la
   explicación didáctica de esta guía. Confirmar población/denominadores, distinción
   entre observación/hipótesis y alcance de la comprobación final separada. No
   ejecutar celdas para leer salidas ni reevaluar test.
3. Para reproducir las comprobaciones desde la raíz:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-closure
   ```
   Ejecuta los bloques previos con las mismas configuraciones, incluidos sus
   entrenamientos; el bloque de patrones no añade modelos ni variantes. Usa CPU
   y memoria locales, lee CSV y no lo modifica, no envía información ni evalúa test.
   No guarda notebook salvo con `--save-outputs`, que sí regenera salidas.
4. Esperado y comprobado: cuatro tablas de 51 filas (tres grupos por 17 atributos)
   y 12 filas de tamaños. Se contrastan índices, separación de test, cuartiles,
   medianas, ceros/positivos, ausentes y denominadores contra los originales.
   Los controles de los bloques anteriores también pasan.
5. Si falla, conservar el mensaje y revisar versión/entorno antes de cambiar la
   interpretación. No borrar grupos o muestras desfavorables, imputar originales
   ni ejecutar test para resolver contradicciones. No autoriza publicación o
   decisiones sobre clientes. Reevaluar test sigue siendo una acción separada.

## Comprobación final en test y reproducción controlada

### Decisión previa y configuración exacta

El 27 de noviembre de 2026 se eligió explícitamente log + PCA + K-Means como
referencia educativa, después de discutir ventajas, contrapartidas, perfiles y
remuestreo. El usuario expresó confianza en la propuesta y, tras resolver sus dudas,
autorizó continuar. La configuración se registró antes de obtener el resultado
de test. Prioriza consistencia observada y perfiles interpretables, sin afirmar
cumplimiento retrospectivo de los tres criterios conservadores anteriores.

- Fuente de identidad: `FINAL_REFERENCE_SPEC` en `scripts/creditcard_clustering.py`.
  Mediana → log1p en los ocho `LOG_AMOUNT_COLUMNS` → StandardScaler → primeras
  siete componentes PCA → K-Means de tres grupos, 20 inicializaciones y semilla 42.
- Objetos reutilizados: `log_preprocessor`, `log_pca`, `log_models['pca_7', 3]`,
  aprendidos en las 6.265 filas de entrenamiento. No se añade validación al ajuste.
  PCA calculó todas las direcciones; el modelo usa solo las primeras siete.
- `evaluate_fixed_reference` transforma/predice y calcula métricas sin fit ni
  selección de candidatos. Se comprueba identidad/configuración y huella de los
  objetos antes/después. No se cambian hiperparámetros ni nombres según test.

### Resultados realmente observados

Fuente: celda etiquetada `test-evaluation` y su tabla en el notebook. Las métricas
usan todas las filas de cada partición en el mismo espacio log/PCA de siete
componentes; no son las silhouette del espacio común original de la comparación
anterior. Validación y test contienen clientes distintos del mismo dataset.

| Métrica | Validación, 1.342 clientes | Test, 1.343 clientes |
|---|---:|---:|
| Silhouette | 0,245686 | 0,252653 |
| Davies–Bouldin | 1,513960 | 1,498178 |
| Calinski–Harabasz | 430,530972 | 439,307166 |
| Distancia cuadrada media al centro asignado | 8,391869 | 8,421505 |

Tamaños de test: 415 (30,90 %), 478 (35,59 %) y 450 (33,51 %) en grupos 0/1/2.
En test, compras/anticipos positivos por grupo: 95,4 %/11,1 %, 38,7 %/92,9 % y
100 %/36,4 %. Son porcentajes dentro del grupo y atributo observado, no aciertos.
Se mantienen los perfiles generales de validación, sin imponer homogeneidad o
necesidades individuales. Tablas originales, cuartiles y denominadores guardados.

La huella de objetos antes/después coincide:
`46adde4e6f6754353fe03b17650751188c634153e021443856522fa55c573a61`.
Es una comprobación de que no cambiaron en esa ejecución, no un identificador
universal independiente de versiones de Python/librerías.

Interpretación: comportamiento geométrico y perfiles generales parecidos a
validación en este test del mismo origen. No se ha demostrado estabilidad universal,
ausencia de sobreajuste, utilidad comercial ni rendimiento externo/temporal.
La distancia está en espacio preparado, no dinero. No se calcula ARI entre
particiones de clientes distintos ni exactitud sin categorías reales.
El EDA inicial ya observó información global: no se declara test nunca observado
en ninguna fase. No se consultaron en test los otros modelos o el detector.

### Verificar sin volver a consultar test

1. Rama `feat/creditcard-study`, base `fd77987` y cambios locales; mismos recursos
   documentados para el cierre. Abrir **Comprobación final de la referencia elegida**,
   su configuración y **Resultado de la comprobación final en test** en el notebook.
   Leer salidas guardadas no ejecuta cálculos ni modifica archivos.
2. Confirmar configuración previa, 1.343 filas, métricas y tamaños anteriores;
   leer las limitaciones y la coincidencia de huellas, sin ejecutar la celda.
3. Para reproducir desarrollo sin reevaluar test:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-closure
   ```
   Reproduce los entrenamientos de desarrollo y perfiles con CPU/memoria locales,
   pero excluye la celda `test-evaluation`. Sin modificación del notebook por defecto.
   Con `--save-outputs` regenera solo desarrollo y verifica que las salidas guardadas
   de test permanecen intactas. Este modo también se comprobó después de guardar test.
4. Si aparecen discrepancias, conservar mensaje y revisar versión/entorno y fuente
   de las cifras. No cambiar el modelo buscando repetir un resultado ni volver a
   consultar test como diagnóstico rutinario. No autoriza publicación o intervención.

### Reproducción explícita de test: no es la revisión habitual

La primera ejecución autorizada fue:
```bash
.venv/bin/python scripts/verify_creditcard_eda.py --include-test-evaluation --save-outputs
```
Este comando reproduce desarrollo y vuelve a consultar test con la configuración
fijada; `--save-outputs` también modifica el notebook local. No cambia CSV, envía
datos, reajusta con test o publica. No debe ejecutarse rutinariamente ni para
elegir ajustes: su inclusión aquí documenta la ejecución, no concede autorización
para futuras consultas. VS Code «Ejecutar todo» también ejecuta esa celda a pesar
de su etiqueta. Test ya fue consultado y no se usará para nuevas selecciones.

Controles ejecutados: referencia/objetos sin cambios, separación de índices,
transformaciones/predicciones, distancias, métricas, tamaños y perfiles contra los
objetos reales. La evaluación pasó sin reajuste; el resultado no es un criterio
operativo de aprobación ni prueba de beneficio para clientes o negocio.

## Ciclo de vida del estudio

### K-Means: comparación inicial de entrenamiento

Este apartado conserva el alcance del primer bloque K-Means. Sus pendientes de
entonces se resuelven o delimitan en las secciones posteriores y el cierre anterior;
no representa por sí solo el estado actual de todo el estudio.

- Implementación única: `scripts/creditcard_clustering.py`, invocada por el notebook
  y su verificador. K-Means de 2 a 12 grupos, 20 inicializaciones, semilla 42;
  22 ajustes en total con las 6.265 filas. Se limita a un hilo de cálculo para
  evitar sobrecarga local. No se ajusta con validación/test.
- Espacios: 17 atributos preparados y primeras siete componentes del PCA existente.
  Silhouette usa las mismas 1.500 filas aleatorias, semilla 42, para todos los ajustes;
  Davies–Bouldin y Calinski–Harabasz usan las 6.265. No se comparan inercias entre
  espacios como si fueran la misma magnitud. `X` conserva sus 17 atributos.
- Resultado: tres grupos maximiza silhouette en cada espacio dentro del rango
  examinado: 0,258428 en atributos y 0,289524 en PCA. No son aciertos ni una prueba
  de mejor separación en los atributos originales. La selección es exploratoria,
  con una sola semilla y una sola muestra para silhouette.
- Tamaños menor/mayor con tres grupos: 844/4.308 en atributos y 848/4.309 en PCA.
  Los tamaños parecidos no prueban que contengan los mismos clientes. Se conservan
  tablas de todos los ajustes, modelos y curvas para inspección.
- Pendiente: otras semillas, remuestras, asignaciones de validación, sensibilidad
  a preparación y perfiles antes de adoptar configuración. No se evalúa test ni
  se procede todavía a otros algoritmos. No hay segmentos comerciales validados.

### Verificar K-Means inicial

1. Rama `feat/creditcard-study`, cambios locales. Requiere `.venv`, `uv.lock`,
   `pyproject.toml`, el notebook, `data/credit_card.csv` y ambos scripts de tarjetas.
2. Desde la raíz del proyecto ejecutar:
   ```bash
   .venv/bin/python scripts/verify_creditcard_eda.py --include-kmeans
   ```
   Lee el CSV y realiza cálculos locales hasta la comparación inicial; no guarda
   el notebook, no envía datos, no altera registros remotos ni evalúa test. Genera
   un kernel temporal. No ejecuta la selección final ni los otros algoritmos.
3. Esperado y comprobado: 22 modelos; candidatos de tres grupos y cifras anteriores;
   controles de índices, número de atributos, centros, inercia, tamaños y convergencia.
   Los controles previos de preparación/PCA siguen activos. Abrir las tablas y curvas
   guardadas en **Clustering: ¿cuántos segmentos? Codo + Silhouette** sin ejecutar celdas.
4. `--save-outputs` sí modifica el notebook local regenerando salidas. Si falla o las
   cifras difieren, conservar el error y revisar entorno/versión antes de seguir;
   no ajustar parámetros buscando una puntuación predeterminada. No autoriza publicación.

- Fuente: CSV ya incluido en el repositorio docente; su enlace descriptivo está en
  el notebook. No se ha descargado una versión nueva ni verificado una divisa.
- Preparación: compartida, ajustada solo en entrenamiento y comprobada. No se aprende de test.
- Experimentos: configuración y particiones explícitas, modelos y diagnósticos locales
  reproducidos. Referencia educativa elegida antes de test y evaluación final
  completada sin reajuste, sin supuesto «ganador» operativo.
- Entrega: notebook y verificador local; sin modelo empaquetado, CI nueva ni despliegue.
- Operación: no hay campañas, scoring crediticio, alertas, seguimiento de clientes,
  revisión de fraude o reentrenamiento automático. No se afirma experiencia de producción.
- Actualizaciones: se conservarán decisiones y versiones, sin promover modelos por
  feedback no validado. Una aplicación futura requeriría otro alcance y autorización.
