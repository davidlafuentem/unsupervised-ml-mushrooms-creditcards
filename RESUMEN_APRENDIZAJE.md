# Guía conjunta de aprendizaje y verificación

**Autor de los estudios y esta documentación:** David Lafuente —
[@davidlafuentem](https://github.com/davidlafuentem).
Trabajo realizado con **asistencia de IA mediante OpenCode** en código,
documentación, explicaciones, análisis y comprobaciones, a partir del
[taller de Factoria F5 y sus autores](https://github.com/Factoria-F5-madrid/IA-Project-Unsupervised-ML).
No se atribuyen al autor los datasets ni el material docente heredado.

Navegación: [verificación conjunta](#verificar-la-entrega-conjunta),
[tarjetas](#guia-tarjetas) y [setas](#guia-setas).

## Verificar la entrega conjunta

1. **Versión y recursos:** usar `main` del repositorio
   `davidlafuentem/unsupervised-ml-mushrooms-creditcards` y anotar `git rev-parse HEAD`
   (solo lectura). Se necesitan ambos notebooks, ambos CSV de `data/`, todos los
   scripts y pruebas incluidos, `pyproject.toml` y `uv.lock`. No requiere modelos
   externos, credenciales, servicios de pago ni nuevos datasets. Los commits de
   origen son setas `14aabd5` y tarjetas `5df5e1e`, con entorno común `fd77987`.
   Las referencias a ramas y cambios locales en los apartados por etapas son
   históricas: sus comandos también se aplican a esta versión integrada en `main`.
2. **Entorno:** desde la raíz del repositorio ejecutar
   `uv sync --locked --python 3.12`. Descarga dependencias si faltan y crea o ajusta
   `.venv` local; no cambia GitHub ni ejecuta modelos. Se utilizó Python 3.12.11.
   `uv lock --check --offline` y `uv pip check` deben confirmar lock y compatibilidad.
3. **Autoría y lectura:** abrir README, esta guía, PROJECT_LOG y la primera celda
   de cada notebook. Deben indicar David Lafuente, su perfil GitHub, asistencia de
   IA mediante OpenCode y procedencia del taller. Leer no ejecuta código ni cambia
   archivos. Revisar por separado resultados de setas y tarjetas; no equiparar
   exactitud de clasificación con métricas de agrupamiento.
4. **Pruebas unitarias:** ejecutar
   `.venv/bin/python -m unittest discover -s tests -v`.
   Se esperan 11 pruebas sintéticas correctas. Pueden crear cachés locales; no
   modifican CSV ni notebooks y no evalúan el test reservado de los estudios.
5. **Integración de setas:** ejecutar
   `.venv/bin/python scripts/verify_mushrooms_preparation.py --include-overfit`.
   Se esperan mensajes `OK` de preparación, PCA, algoritmos, anomalías y diagnóstico
   interno. Reproduce desarrollo con CPU/memoria local y kernel temporal; omite
   la evaluación de test y conserva sus salidas. Sin `--save-outputs` no guarda
   el notebook ni modifica el CSV; no envía datos a servicios externos.
6. **Integración de tarjetas:** ejecutar
   `.venv/bin/python scripts/verify_creditcard_eda.py --include-closure`.
   Se esperan mensajes `OK` de desarrollo y cierre descriptivo, sin reevaluar test.
   Usa CPU/memoria local y kernel temporal; no guarda notebook ni cambia CSV ni
   servicios externos. Evitar ejecutar ambos verificadores a la vez si falta memoria.
7. **Si falla:** conservar el mensaje y revisar versión, archivos y entorno antes
   de cambiar código o interpretar cifras. No modificar datasets, buscar mejores
   métricas ni usar test como diagnóstico. No añadir `--include-test-evaluation`
   ni usar «Ejecutar todo» para esta revisión. Ninguno de estos pasos autoriza
   commits, publicación, nuevas evaluaciones finales o decisiones de consumo/crédito.

Los resultados realmente ejecutados de la integración se registran en
[PROJECT_LOG.md](PROJECT_LOG.md); las expectativas anteriores no sustituyen esa evidencia.
Las fuentes de cifras son las salidas de cada notebook; los scripts compartidos
definen los cálculos reutilizables y `uv.lock` fija las versiones de dependencias.

<a id="guia-tarjetas"></a>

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
---

<a id="guia-setas"></a>

# Setas: aprendizaje, entorno y comprobaciones

## Versión local de la entrega de setas

- Rama de origen de setas: `feat/mushrooms-eda`; integrada en la entrega conjunta `main`.
- Entorno compartido: commit `fd77987` (`chore: configure reproducible Python environment`).
- El cierre del estudio se identifica por el asunto
  `feat: complete mushroom study and validation`. Para consultar su identificador:
  ```bash
  git log -1 --oneline --grep='^feat: complete mushroom study and validation$' feat/mushrooms-eda
  ```
  Este comando solo lee el historial local. No publica, fusiona ni modifica archivos.
- Tarjetas se desarrolló por separado y ahora se incluye en la misma entrega;
  sus resultados y protocolo están en la primera parte de esta guía.

## Entorno preparado

- Python utilizado: **3.12.11**.
- `.venv/` contiene el Python y las librerías exclusivos de este proyecto.
- `pyproject.toml` define las dependencias y la versión admitida de Python.
- `uv.lock` registra las versiones exactas instaladas. No se edita a mano.
- El análisis inicial, la preparación, las visualizaciones PCA 2D y t-SNE, y la
  comparación interna de componentes con Random Forest están completados y comprobados.
  Se ha contrastado K-Means entre 2 y 16 grupos y comparado con Ward, GMM y DBSCAN.
  Isolation Forest y la línea base supervisada en test también están ejecutados y
  comprobados. Se incorporó diagnóstico de sobreajuste y se cerraron las conclusiones
  eligiendo Random Forest para clasificación; el prototipo con abstención fue retirado.
  El notebook de tarjetas también está completado en esta versión conjunta.

## Comprobar y abrir el proyecto

1. En una terminal, entrar en la carpeta clonada:
   ```bash
   cd unsupervised-ml-mushrooms-creditcards
   ```
2. Comprobar Python (solo lectura):
   ```bash
   .venv/bin/python --version
   ```
   Resultado esperado en este equipo: `Python 3.12.11`.
3. Abrir JupyterLab:
   ```bash
   uv run --locked jupyter lab
   ```
   Inicia un servidor local; no publica el proyecto. Abre el notebook de setas.
   Editar y guardar el notebook sí modifica el archivo local. Para detener el
   servidor, pulsa `Ctrl+C` en la terminal y confirma si lo solicita.
4. Si utilizas VS Code, en el notebook selecciona **Seleccionar kernel →
   Entornos de Python → .venv/bin/python**. El nombre antiguo del kernel en
   el notebook de setas no demuestra qué Python está ejecutándose.

Si falta el entorno, ejecutar `uv sync --locked --python 3.12` desde la carpeta
del proyecto. Este comando descarga dependencias si hace falta y crea o ajusta
`.venv`; no cambia GitHub. Si falla, conservar el error y revisarlo antes de
continuar, sin instalar paquetes en el Python global.

## Conceptos breves

- **Clustering:** agrupar observaciones por similitud, sin entrenar con categorías conocidas.
- **Setas:** `class` se reserva para comparar los grupos con las categorías reales;
  el clasificador Random Forest es una comparación supervisada separada.
- **Tarjetas:** no hay categorías de referencia; hay que interpretar los perfiles
  de clientes además de calcular métricas.
- Las conclusiones incluidas en la plantilla son orientativas: debemos comprobarlas
  con nuestros resultados, no presentarlas como resultados ya obtenidos.

## Setas: análisis inicial

Fuente de los resultados: celdas de exploración ejecutadas de
`workshop-clustering-Mushrooms.ipynb`, usando `data/mushrooms.csv`.

- **8.124 filas, 22 atributos y una etiqueta** (`class`). Las letras representan
  categorías, no cantidades.
- **Nulo encubierto:** un texto que representa información ausente, pero que
  `isna()` no reconoce. Aquí hay 2.480 signos `?` en `stalk-root` (30,53 %).
- **Columna constante:** tiene el mismo valor en todas las filas. `veil-type`
  no sirve para distinguir observaciones.
- No se encontraron filas completas duplicadas.
- Categorías reales: 4.208 setas comestibles y 3.916 venenosas. Los modelos de
  agrupación no deben usar esa etiqueta como atributo.
- En esta fase inicial no se modificó el CSV ni se realizó la limpieza. El análisis no permite
  decidir si una seta puede consumirse con seguridad.

### Verificar este paso

1. Usar la rama local `feat/mushrooms-eda`, en la versión indicada al inicio, y el
   entorno descrito arriba. Se necesitan el notebook, el CSV de setas y el script.
2. Desde la carpeta del proyecto, ejecutar:
   ```bash
   uv run --locked python scripts/verify_mushrooms_eda.py
   ```
   Lee el CSV y ejecuta solo las celdas del análisis inicial, sin guardar cambios
   en el notebook ni enviar datos a servicios externos. Jupyter puede crear
   archivos locales temporales de ejecución; `uv` puede restaurar dependencias
   si faltan. Resultado esperado: gráfico generado y **9 comprobaciones superadas**.
3. Abrir el notebook de setas y revisar hasta **«Tratar aquellos valores que
   entendamos que sean nulos»**, sin ejecutar esa sección ni las siguientes.
   Las salidas guardadas deben mostrar los resultados indicados arriba y cuatro
   gráficos de frecuencias: `class`, `stalk-root`, `odor` y `habitat`.
4. Si falla, conservar el error y revisar que se utiliza `.venv` y están los
   recursos indicados. No ejecutar todavía todo el notebook: contiene ejercicios
   posteriores pendientes.

Para regenerar las salidas guardadas se puede añadir `--save-outputs` al comando.
Esa opción **sí modifica el notebook local**. No crea commits ni publica nada.

## Setas: preparación de los datos

Fuente única del procedimiento: las celdas de preparación de
`workshop-clustering-Mushrooms.ipynb`. El verificador ejecuta esas celdas, no una
segunda implementación de la limpieza.

- `df` conserva el original; `df_clean` convierte los 2.480 signos `?` en ausentes.
  No se elimina ninguna fila y el CSV permanece intacto.
- `y` contiene las categorías reales (`e`, comestible; `p`, venenosa). `y_bin`
  conserva la misma referencia con 0 y 1, respectivamente. Ninguna entra en `X`.
- Se conserva la separación de la plantilla: semilla 42, 33 % para test,
  sin añadir estratificación (reparto forzado de proporciones por categoría).
  Resultado comprobado: **5.443 filas de entrenamiento y 2.681 de test**.
- Se detectan los atributos constantes en entrenamiento: solo `veil-type`.
  Tras excluirlo quedan **21 atributos categóricos**.
- `preprocessor` es la única transformación compartida: aprende la moda y las
  categorías únicamente del entrenamiento. La moda de `stalk-root` es `b`.
  Rellenar con ella no demuestra que los valores desconocidos fueran realmente `b`;
  puede ocultar información sobre la ausencia y aumentar esa categoría.
- One-hot representa cada categoría con su propia columna 0/1, sin asignar un
  orden artificial a las letras. Se usa `OneHotEncoder` en lugar de llamadas
  independientes a `get_dummies` para garantizar columnas iguales en ambos grupos.
  Una categoría futura no vista se representa con ceros en las columnas de ese
  atributo; no se aprende automáticamente. Este caso se probó con datos inventados.
- Resultado comprobado: `X` tiene **8.124 filas y 115 columnas**, numéricas, binarias
  y sin ausentes. `X_train` y `X_test` conservan los índices de sus etiquetas.
  No se aplica escalado adicional a estas columnas binarias en este bloque.
- La transformación no se ajusta con test, pero el EDA previo sí examinó el
  conjunto completo. No presentamos test como datos nunca observados.
  La selección futura de modelos necesitará validación dentro de entrenamiento,
  sin usar repetidamente test para elegir configuraciones.
- Este bloque prepara los datos; no ejecuta PCA, clasificadores ni clustering.
  El PCA 2D se documenta a continuación. No hay conclusiones verificadas sobre
  calidad de clasificadores ni seguridad para consumir setas.

### Verificar la preparación

1. Versión: rama local `feat/mushrooms-eda`, entrega identificada al inicio de esta guía.
   Requisitos: `.venv` descrito arriba, el notebook, `data/mushrooms.csv` y
   `scripts/verify_mushrooms_preparation.py`. No requiere servicios externos.
2. En la terminal de VS Code, desde la carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py
   ```
   Lee el CSV y ejecuta hasta la separación/preparación. Crea conexiones temporales
   locales de Jupyter que se limpian al terminar; no guarda el notebook, no modifica
   el CSV, no entrena modelos y no envía información a servicios externos.
   Resultado esperado: `X=(8124, 115), entrenamiento=(5443, 115), test=(2681, 115)`
   y mensajes de integridad y CSV intacto. Este procedimiento se ejecutó con éxito,
   también con `--save-outputs` para guardar las salidas de las celdas locales.
3. En VS Code, abrir el notebook y revisar las salidas desde **«Tratar aquellos
   valores que entendamos que sean nulos»** hasta **«Train / test split»**.
   Si se desea continuar interactivamente, reiniciar el kernel y ejecutar desde el
   principio hasta ese bloque: las salidas guardadas no cargan variables en el
   kernel abierto. Reiniciar borra solo las variables en memoria. Detenerse antes
   de **PCA** si solo se está comprobando la preparación. Para incluir la nueva
   proyección, seguir la comprobación de PCA documentada a continuación.
4. Si falla una comprobación, conservar el error y revisar el entorno y los
   archivos indicados; no continuar con modelos ni modificar el CSV para forzar
   que pase. Para regenerar salidas, añadir `--save-outputs`: esa opción sí
   modifica el notebook local, sin commits ni acciones remotas.

## Setas: PCA en dos dimensiones

- Fuente del cálculo: celda PCA del notebook. Se ajusta `PCA(n_components=2,
  svd_solver='full')` únicamente con los 115 atributos numéricos de las 5.443 filas
  de entrenamiento, sin etiquetas ni test. Se conservan los índices de cada fila.
- El objetivo es representar cada seta mediante dos componentes PCA conservadas,
  nuevas variables que combinan las 115 columnas one-hot, no columnas originales
  seleccionadas. Los ejes representan componentes y las coordenadas son los valores
  de cada seta en esos ejes. Diez componentes dan diez dimensiones; mostrar solo
  las dos primeras no muestra toda la variación retenida por las diez.
  No se está clasificando ni buscando clusters. Los colores representan las
  categorías reales y se añaden después de calcular las coordenadas.
- La tabla y los ejes del notebook se generan desde `pca.explained_variance_ratio_`:
  esa salida ejecutada es la referencia para los porcentajes de variación retenida,
  no una tasa de aciertos. El plano deja fuera parte de la variación original.
- Inspección visual realizada: en la orientación mostrada, las concentraciones de
  la izquierda son principalmente venenosas; a la derecha se mezclan categorías
  reales. No se demuestra separación completa, rendimiento en test ni seguridad
  para consumir setas.
- PCA centra las columnas automáticamente, pero aquí no se igualan sus varianzas.
  No se ha comparado esta representación con otras formas de preparar los datos.

### Verificar PCA

Revisión solo del texto (sin ejecutar modelos): en `feat/mushrooms-eda`, abrir
**PCA** del notebook y el apartado de setas del README. Comprobar que las dos
componentes son variables derivadas de las 115 columnas, no columnas seleccionadas,
y que diez componentes no equivalen a dos dimensiones. Los ejes representan
componentes; las coordenadas son valores de cada seta. Esta lectura no modifica
archivos ni reevalúa test. Si hay contradicciones, comunicar la frase antes de seguir.

1. Usar la misma rama y los requisitos de la preparación. Desde la terminal de
   VS Code, en la carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-pca
   ```
   Ejecuta EDA, preparación y PCA; lee el CSV y crea conexiones temporales locales.
   No guarda el notebook ni cambia el CSV. No ejecuta Random Forest ni clustering,
   no envía datos a servicios externos y no implica autorización de publicación.
2. Resultado esperado: mensajes `OK` de preparación y PCA; dimensiones `(5443, 2)`
   para la proyección, porcentajes positivos cuya suma es menor que 100 y gráfico
   generado. El verificador comprueba ajuste y centrado sobre entrenamiento,
   alineación de índices, direcciones perpendiculares y consistencia de la varianza.
   Esta comprobación se ejecutó correctamente y también se guardaron las salidas
   usando `--save-outputs` (esa opción sí modifica el notebook local).
3. Abrir el notebook y revisar **PCA**, su tabla, gráfico y explicación. Para
   comprobarlo en la sesión interactiva, reiniciar el kernel y ejecutar desde el
   principio hasta esa celda, incluida; reiniciar elimina las variables en memoria,
   pero no modifica el CSV. Detenerse antes de la celda de **Random Forest**,
   todavía pendiente. No ejecutar todo el notebook.
4. Si aparece un error, conservarlo y revisar los requisitos antes de continuar.
   No ajustar el código ni los datos para forzar una separación visual de categorías.

## Setas: estudio interno del número de componentes

- Fuente del procedimiento: celda bajo **«Comparar componentes PCA sin elegir con
  test»**, anteriormente la ejecución `[19]` que produjo `KeyError: 'y'`.
  Los números entre corchetes indican orden de ejecución, no identidad fija de celda.
- El fallo se debía a dibujar `scores` vacío dentro de un bucle que solo tenía
  comentarios. Ahora se calculan los resultados y después se dibuja una única curva.
- Se separan las 5.443 filas de entrenamiento en **4.082 para aprendizaje interno**
  y **1.361 para validación**, con 25 % de validación, estratificación por categoría
  real y semilla 42. Test queda fuera del estudio.
- Una copia sin ajustar de la transformación aprende la moda y el vocabulario
  únicamente con aprendizaje interno. PCA también aprende solo de esas filas.
  Se conserva la exclusión de `veil-type`, constante en el entrenamiento original.
- Se comparan 1, 2, 5, 10, 20, 40, 80 y el máximo disponible de componentes. Se
  calculan una vez todas las direcciones PCA y se usan sus primeras columnas para
  cada comparación. Cada Random Forest tiene 100 árboles y semilla 42.
- La tabla y la referencia sin PCA se generan en el notebook; son la fuente de los
  resultados. **Exactitud** mide la proporción de categorías predichas que coinciden
  con las reales entre las 1.361 filas de validación; no es varianza explicada.
- No se ha elegido ni evaluado un modelo definitivo en test. Una sola separación
  no mide estabilidad ni garantiza resultados futuros. No valida seguridad alimentaria.
- Hipótesis pendiente, no implementada: contrastar tres clusters y estudiar un
  clasificador específico para la zona mezclada. La separación visual del PCA no
  basta para confirmar grupos en los atributos originales; cualquier sistema por
  zonas debe asignar datos nuevos sin consultar sus categorías reales y evaluar
  el recorrido completo frente a un clasificador único.

### Verificar la celda corregida

1. Misma rama local `feat/mushrooms-eda`, versión indicada al inicio, y mismos
   recursos de preparación. Cerrar o guardar conscientemente cualquier edición
   pendiente en VS Code antes de recargar el archivo modificado en disco: no
   sobrescribirlo con una versión antigua que aún conserve el error.
2. Desde la terminal, en la carpeta del proyecto, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-component-study
   ```
   Lee el CSV, ejecuta los bloques anteriores y entrena los bosques localmente para
   comparar componentes. Consume CPU local; no guarda el notebook, no modifica
   el CSV, no evalúa test ni envía datos fuera. No publica ni cambia registros remotos.
3. Resultado esperado: mensajes `OK` de preparación, PCA y estudio; lista de
   componentes y exactitudes entre 0 y 100 %, con igual número de entradas en ambos;
   gráfico generado y ausencia del error `KeyError: 'y'`. Se ejecutó correctamente,
   también con `--save-outputs` para guardar las salidas locales. El verificador
   comprueba separación de índices, transformación aprendida internamente, ajuste
   de PCA y que la celda no consulte las variables de test ni el dataset completo.
4. En el notebook, con `.venv` seleccionado, reiniciar el kernel y ejecutar desde
   el principio hasta la celda bajo **«Comparar componentes PCA sin elegir con test»**,
   incluida. Para revisar solo esta corrección, detenerse antes de **t-SNE**.
   Para incluir la visualización posterior, seguir la guía de t-SNE a continuación.
   La celda anterior de
   línea base en test sigue siendo un ejercicio pendiente; el estudio de componentes
   es autónomo y no necesita que se haya completado esa línea base.
5. Si falla, conservar el error y detenerse. No cambiar test para reproducir los
   porcentajes observados. Añadir `--save-outputs` al verificador sí modifica el
   notebook local y sustituye sus salidas, sin commits ni publicación.

## Setas: visualización t-SNE

- Fuente del procedimiento y ajustes: celda de **t-SNE** del notebook. Usa 2.000
  filas seleccionadas al azar de entrenamiento con semilla 42 y sin consultar
  etiquetas. Los 115 atributos one-hot preparados entran en el cálculo.
- Configuración: dos dimensiones, distancia euclídea, `perplexity=30`, inicio PCA,
  aprendizaje automático, máximo 1.000 iteraciones, Barnes-Hut con ángulo 0,5,
  semilla 42 y un trabajo de cálculo de vecinos. No se han comparado ajustes.
- Se dibujan las mismas filas en ambos gráficos. El PCA conserva su ajuste sobre
  todo entrenamiento y t-SNE aprende solo de la muestra: no es una comparación
  controlada de rendimiento. Las etiquetas reales se añaden solo como colores.
- Las salidas ejecutadas del notebook son la referencia del mapa y de los recuentos
  de categorías de la muestra. Se observa mayor separación visual de colores en
  varias zonas de t-SNE, pero no se confirma un número de clusters ni exactitud
  de clasificación. Las distancias entre islas, sus áreas y los huecos pueden
  distorsionar la estructura original. No hay porcentaje de varianza explicado por
  estos ejes. No se ha comprobado estabilidad con otras muestras o semillas.
- La implementación de scikit-learn no permite aplicar `transform` a una fila nueva
  para situarla directamente en este mapa. No se utiliza como clasificador ni se
  aplicará clustering sobre estas coordenadas en este bloque.

### Verificar t-SNE

1. Rama local `feat/mushrooms-eda`, versión indicada al inicio; mismos archivos y entorno
   `.venv` de preparación. Desde la terminal de VS Code, en la carpeta del proyecto:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-tsne
   ```
   Ejecuta EDA, preparación, PCA, comparación interna de componentes y t-SNE.
   Consume CPU local y crea conexiones temporales de Jupyter; no guarda el notebook,
   no modifica el CSV ni envía datos a servicios externos. No evalúa test ni
   ejecuta clustering. No implica autorización de publicación.
2. Resultado esperado: mensajes `OK` de todos esos bloques; muestra de `(2000, 115)`
   atributos y mapa de `(2000, 2)`, valores finitos y dos gráficos lado a lado.
   Los colores deben corresponder a las etiquetas de las mismas filas. El verificador
   comprueba selección reproducible, índices, exclusión de test y que `fit_transform`
   recibe únicamente los atributos, no las etiquetas. Esta ejecución se completó
   correctamente con `--save-outputs` y el gráfico fue inspeccionado visualmente.
3. En VS Code, abrir el notebook con el kernel `.venv`; si las variables anteriores
   ya están cargadas, ejecutar solo la celda bajo **t-SNE**. Si no lo están, reiniciar
   el kernel y ejecutar desde el principio hasta esa celda, incluida. Reiniciar
   borra las variables en memoria. **Detenerse antes de Clustering**: ese bloque
   queda fuera de esta comprobación. K-Means ya tiene su propia guía a continuación;
   los demás algoritmos siguen incompletos. Las salidas guardadas no cargan variables en tu sesión.
4. Si aparece un error, conservarlo y detenerse; no cambiar categorías ni buscar
   ajustes solo para separar colores. Añadir `--save-outputs` al comando anterior
   sí actualiza las salidas del notebook local, sin cambiar datos ni GitHub.

## Setas: hipótesis de tres grupos con K-Means

- Fuente del procedimiento, perfiles y métricas: las tres celdas del notebook entre
  **Clustering** y **Comparativa de algoritmos de clustering**. Solo usan las 5.443
  filas de entrenamiento. No agrupan el mapa t-SNE ni consultan test.
- Se comparan las 115 columnas one-hot y PCA con 10 componentes, ajustado en
  entrenamiento. `n_components=10` controla coordenadas, mientras `k=3` controla
  grupos. El notebook muestra los tres pesos de mayor magnitud de cada componente;
  son una ayuda de lectura, no diez atributos seleccionados ni la fórmula completa.
- K-Means: `k=2..16`, 20 inicializaciones y semilla 42. Silhouette se calcula sobre
  las mismas 1.500 filas aleatorias en todos los ajustes, con distancia euclídea;
  la inercia usa todas las filas. Las categorías reales solo se añaden después.
- La composición con tres grupos apoya la hipótesis descriptiva de dos grupos
  predominantemente venenosos y uno mezclado, tanto con PCA como sin PCA. No todos
  los grupos predominantemente venenosos son puros y el mezclado contiene venenosas.
  No se puede convertir esa descripción en decisiones de consumo.
- El rango inicial 2 a 8 se amplió hasta 16 al seguir aumentando silhouette en ocho.
  En el rango ampliado, nueve tiene la mayor silhouette en ambas representaciones;
  catorce puntúa menos que ocho y nueve. No se confirma un número verdadero de
  poblaciones. Las métricas de espacios distintos no prueban superioridad de uno.
- Las semillas 7 y 21 reproducen la partición de tres grupos de semilla 42 en cada
  espacio: ARI entre agrupamientos igual a 1. Solo se verifica sensibilidad a esas
  inicializaciones; no estabilidad frente a muestras nuevas o algoritmos distintos.
- ARI y NMI frente a las categorías reales se muestran como diagnóstico posterior,
  no como exactitud ni criterio utilizado para aprender los grupos. El clasificador
  específico para la zona mezclada no se ha implementado.
- El bloque **«Ampliación: ¿qué ocurre con 14 grupos?»** compara 8, 14 y el mejor
  `k` del rango por representación, muestra tamaños y composición, y los repite con
  semillas 7 y 21. Con nueve grupos en PCA, ambas repeticiones dan ARI 1 frente a
  semilla 42; sin PCA dan 1 y aproximadamente 0,927. Catorce cambia más, especialmente
  sin PCA. Esto no verifica estabilidad por remuestreo ni rendimiento en datos nuevos.
- El mapa t-SNE coloreado por K-Means de 14 grupos fue inspeccionado: algunas islas
  se reparten entre varios grupos y un mismo grupo ocupa islas separadas. No se
  confirma correspondencia uno a uno ni se definieron islas de referencia para medirla.

### Verificar la hipótesis de tres grupos

1. Misma rama local `feat/mushrooms-eda`, versión indicada al inicio, `.venv`, notebook,
   CSV y verificador. Desde la carpeta del proyecto ejecutar:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-kmeans
   ```
   Lee datos y ejecuta los bloques anteriores, 30 ajustes de comparación y 16
   repeticiones con semillas alternativas en la ejecución actual. Consume CPU local y crea conexiones
   temporales de Jupyter; no modifica CSV ni notebook, no envía datos fuera y no
   evalúa test. No implica publicación ni ejecución de otros algoritmos pendientes.
2. Resultado esperado: mensajes `OK`, tablas para dos representaciones y quince
   cantidades de grupos; cada perfil suma 5.443 filas por espacio y cantidad de grupos,
   y se generan los gráficos. Se comprueban ajuste PCA sobre entrenamiento, índices,
   parámetros, recuentos y rangos de métricas. Ejecutado correctamente, también
   con `--save-outputs` para guardar las salidas locales.
3. En VS Code, con variables previas cargadas, ejecutar las tres celdas desde
   **Clustering** hasta la celda de **«Ampliación: ¿qué ocurre con 14 grupos?»**, incluida. Si el
   kernel se reinició, ejecutar desde el principio hasta ese punto. Revisar los
   recuentos reales y los gráficos; no interpretar el número de grupo como una
   categoría biológica. Detenerse antes de **Comparativa de algoritmos de clustering**.
4. Si falla, conservar el error y detenerse. No alterar categorías ni seguir ampliando
   el rango buscando confirmar un número deseado. `--save-outputs` sí cambia el notebook local;
   las ejecuciones normales no lo guardan ni publican nada.

## Setas: comparación de algoritmos, Ward y distancias DBSCAN

- Fuente del procedimiento: celdas desde **Comparativa de algoritmos de clustering**
  hasta **Visualización final**, en el notebook. La función `evaluar` define una
  sola vez población, cobertura y métricas para todas las comparaciones.
- Comparación principal: 5.443 filas de entrenamiento y diez componentes PCA.
  K-Means reutiliza el candidato de nueve grupos; Ward y GMM usan ese mismo número
  sin declararlo óptimo para ellos. GMM: tres inicializaciones, máximo 300 iteraciones,
  covarianza completa, regularización `1e-6` y semilla 42. Convergió en esta ejecución.
- DBSCAN principal: mínimo diez puntos contando el propio punto; radio igual al
  percentil 75 de su distancia al décimo punto. No se ha optimizado con etiquetas.
  Agrupa por densidad, no recibe un número de grupos y puede marcar ruido (`-1`).
- Se muestran silhouette (mayor mejor), Davies–Bouldin (menor mejor), Calinski–Harabasz
  (mayor mejor), ARI y NMI. Las dos últimas usan categorías reales solo a posteriori.
  Todo ruido, un solo grupo o una fila por grupo dejan métricas sin valor.
- Las métricas excluyen ruido, con cobertura explícita. Silhouette usa hasta 1.500
  posiciones aleatorias fijas, filtrando ruido; otras métricas usan todas las filas
  retenidas. No se puede comparar sin matices poblaciones retenidas distintas.
- Ward y K-Means presentan valores internos muy similares; GMM tiene peores valores
  internos con esta configuración. DBSCAN PCA devuelve muchos grupos y excluye filas.
  No se demuestra un algoritmo ganador tras optimización equivalente.
- Dendrograma: Ward sobre 500 filas aleatorias de entrenamiento, últimas 20 ramas.
  Su altura es disimilitud Ward, no venenosidad ni probabilidad; no representa el
  árbol exacto de las 5.443 filas ni confirma nueve grupos.
- Distancias DBSCAN: mismas 2.000 filas de la muestra t-SNE; PCA/euclídea,
  one-hot/euclídea y one-hot/Jaccard. Radios de percentiles 50, 75 y 90 de la distancia
  al décimo punto; nueve ajustes. Silhouette usa la matriz de distancia correspondiente.
  Davies–Bouldin y Calinski–Harabasz no se presentan como métricas de Jaccard.
- Euclídea y Jaccard sobre one-hot producen las mismas particiones con esos radios
  calibrados (ARI entre particiones igual a 1, incluyendo ruido). Con percentiles
  50 y 75 resultan 14 grupos, 79 filas de ruido y 96,05 % de cobertura; con percentil
  90, 12 grupos y 34 filas de ruido. Los dos primeros percentiles coinciden en radio.
  Las 21 categorías activas por fila hacen equivalentes los órdenes de vecindad
  en este one-hot. Silhouette cambia con la distancia aunque la partición no cambie.
- No se ha definido una referencia objetiva para las islas de t-SNE ni medido su
  correspondencia con DBSCAN. No se convierte ruido ni grupos en comestibilidad.

### Verificar esta comparación

1. Rama local `feat/mushrooms-eda`, versión indicada al inicio. Recursos: notebook,
   `data/mushrooms.csv`, `.venv` y el verificador. Desde la carpeta del proyecto:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-algorithms
   ```
   Ejecuta también los bloques anteriores. Usa CPU y memoria locales, inicia un
   kernel temporal y lee datos; no guarda el notebook, no modifica CSV, no consulta
   test ni envía datos a servicios externos. No ejecuta Isolation Forest.
2. Esperado: mensajes `OK`, tabla principal de cuatro algoritmos, GMM convergente,
   dendrograma generado y nueve ajustes de distancias. Cada población declara sus
   filas evaluadas y ruido. El verificador prueba también casos de todo ruido, un
   grupo, una fila por grupo y consistencia de silhouette con matriz precomputada.
   Se ejecutó correctamente con `--save-outputs` para guardar las salidas locales.
3. En VS Code, con variables previas cargadas, ejecutar desde **Comparativa de
   algoritmos de clustering** hasta **Visualización final**, incluidas las celdas
   de dendrograma y distancias. Si el kernel se reinició, ejecutar desde el principio
   hasta ese punto. Para comprobar solo esta comparación, detenerse antes de
   **Detección de anomalías**; ese bloque tiene su propia guía a continuación.
4. Si falla, conservar el error y detenerse. No quitar filas ni modificar radios
   buscando mejores etiquetas. `--save-outputs` sí actualiza el notebook local;
   ninguna de estas comprobaciones autoriza commits, publicación ni uso real.

## Setas: señales de anomalía con Isolation Forest

- Fuente del procedimiento y las puntuaciones: celda de **Detección de anomalías**
  del notebook. Isolation Forest recibe las diez coordenadas PCA de las 5.443 filas
  de entrenamiento, sin etiquetas ni test. Usa 200 árboles, hasta 256 filas por
  árbol, semilla 42, un trabajo de cálculo y `contamination=0.02`.
- Ese 2 % es un umbral exploratorio elegido, no una tasa medida de errores reales.
  `predict=-1` significa atípica según ese umbral; `predict=1`, habitual. Una menor
  puntuación `score_samples` indica mayor rareza relativa, no probabilidad de veneno.
- Resultado ejecutado: 109 filas señaladas, 105 realmente comestibles y 4 venenosas.
  La tabla expresa las tasas respecto a cada categoría real por separado. Estas
  categorías se añaden después del ajuste; no son etiquetas de anomalías confirmadas.
- Se muestran los diez ejemplos con menor puntuación y algunos atributos originales
  previos a imputación para facilitar revisión; los ausentes originales pueden verse
  en esa tabla aunque no haya nulos en la entrada del modelo. No se borra ninguna fila.
- El detector usa diez dimensiones y el gráfico dibuja solo dos: una señal puede
  parecer poco aislada en ese plano. No se ha estudiado estabilidad con otros
  umbrales o muestras. Sin referencia de anomalías reales no se conoce exactitud
  del detector; no se validan seguridad alimentaria ni rendimiento en test.

### Verificar Isolation Forest

1. Rama local `feat/mushrooms-eda`, versión indicada al inicio. Recursos: notebook,
   `data/mushrooms.csv`, `.venv` y el verificador. Desde la carpeta del proyecto:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-anomalies
   ```
   Ejecuta también los bloques anteriores. Consume CPU y memoria locales e inicia
   un kernel temporal; lee datos y entrena modelos localmente. No guarda el notebook,
   no modifica CSV, no consulta test ni envía información a servicios externos.
2. Esperado: mensajes `OK`, puntuaciones finitas e índices alineados, 109 señales
   sobre 5.443 filas en esta versión, tabla por categoría y gráfico generado. El
   verificador comprueba parámetros, relación entre puntuación y umbral, recuentos,
   ejemplos y que el ajuste solo recibe atributos de entrenamiento. Ejecutado
   correctamente, también con `--save-outputs` para guardar las salidas locales.
3. En VS Code, con las variables previas cargadas, ejecutar la celda de **Detección
   de anomalías**. Si el kernel se reinició, ejecutar desde el principio hasta esa
   celda incluida. Debe aparecer una nube gris y las señales de anomalía en rojo,
   además de las tablas. Detenerse al acabar ese bloque; las extensiones son opcionales.
   Para revisar solo la nueva explicación, leer **«Ese 2 % lo elegimos nosotros,
   no lo descubrió el modelo»** antes de la celda: debe distinguir rareza, errores
   y peligrosidad mediante el ejemplo hipotético de alturas. Esa revisión solo
   lee el notebook; no requiere ejecutar código ni cambiar archivos.
4. Si falla, conservar el error y detenerse. No cambiar el umbral buscando que las
   señales sean venenosas ni eliminar registros. `--save-outputs` sí actualiza el
   notebook local; las comprobaciones no autorizan publicación ni decisiones de consumo.

## Setas: línea base supervisada en test

- Fuente del modelo y métricas: celda de **Línea base supervisada: Random Forest y
  evaluación en test**, después de PCA 2D. El usuario autorizó esa evaluación local
  tras fijar 100 árboles, semilla 42 y 115 columnas preparadas sin PCA, sin cambiar
  configuraciones para mejorar el resultado de test. Se usa un trabajo de cálculo;
  los demás ajustes son los predeterminados del entorno fijado por `uv.lock`.
- Entrenamiento: 5.443 filas y categorías reales. Evaluación: 2.681 filas de test,
  con 1.378 realmente comestibles y 1.303 realmente venenosas. Moda y categorías de
  la transformación se aprenden en entrenamiento. El EDA observó el conjunto completo;
  no se declara que test nunca se haya visto durante el proyecto.
- Resultado observado: exactitud 100 % en esta partición; ninguna de las 1.303
  venenosas reales fue predicha como comestible. La matriz ejecutada del notebook
  es la fuente del resultado, con filas reales y columnas predichas claramente rotuladas.
  No garantiza resultados futuros, generalización a otra población ni consumo seguro.
- No se ha evaluado en test el Random Forest con diez componentes PCA ni se ha
  elegido otro ajuste a partir de este resultado. Su estudio previo era de validación
  interna. Tampoco se equipara exactitud supervisada con ARI de clustering.
- La celda lleva la etiqueta `test-evaluation`. El verificador la omite salvo que
  se solicite `--include-test-evaluation`, conservando sus salidas guardadas. Esta
  omisión se comprobó ejecutando el verificador completo de anomalías: el kernel no
  contiene el modelo de línea base. VS Code no aplica esa omisión: ejecutar la celda
  o usar «Ejecutar todo» sí vuelve a calcular la evaluación.

### Revisar o reproducir la línea base

1. Rama local `feat/mushrooms-eda`, versión indicada al inicio; mismos recursos y entorno
   de setas. Abrir el notebook y leer **Línea base supervisada** y su matriz guardada.
   Esta revisión solo lee resultados; no requiere entrenar ni modificar archivos.
2. Comprobar que se indican 100 árboles, semilla 42 y 115 columnas, y que las filas
   de la matriz son categorías reales y las columnas, predichas. Esperado en esta
   revisión: diagonal 1.378 y 1.303, ambas casillas fuera de la diagonal a cero.
3. Si se desea reproducir **la misma configuración autorizada**, ejecutar:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-test-evaluation
   ```
   Entrena localmente esa línea base y vuelve a consultar sus métricas de test.
   Usa CPU local, no guarda el notebook ni modifica CSV o servicios externos.
   No cambiar parámetros en función de esos resultados: repetir no devuelve a test
   la condición de no observado. La configuración fija se reprodujo correctamente,
   con los mismos resultados y sin reajustar el modelo.
4. Esperado: mensajes `OK`, exactitud y matriz consistentes con las predicciones e
   índices, y recuento explícito de venenosas predichas como comestibles. Para guardar
   salidas se puede añadir `--save-outputs`, que sí modifica el notebook local.
   Si hay discrepancias, conservar el error y revisar entorno, datos y versión antes
   de continuar; no modificar datos o modelo para forzar la puntuación observada.
5. Las comprobaciones habituales (`--include-anomalies`, `--include-algorithms`, etc.)
   no ejecutan esa celda a menos que se añada también `--include-test-evaluation`.
   Ningún comando de esta guía autoriza commits, publicaciones ni decisiones de consumo.

## Setas: diagnóstico de sobreajuste y cierre

### Evidencia y fuentes

- Cálculo único en `scripts/mushroom_validation.py`, llamado desde el bloque
  **Diagnóstico de sobreajuste de Random Forest** del notebook y desde las pruebas.
  La configuración sigue siendo `BASELINE_RF_SETTINGS`, definida en importaciones:
  100 árboles, semilla 42, un trabajo de cálculo, sin PCA para clasificar.
- Se usan exclusivamente las 5.443 filas de entrenamiento y sus categorías reales.
  Cinco divisiones estratificadas, barajadas con semilla 42; en cada ronda se aprende
  con cuatro partes y valida con la restante. Imputación y vocabulario se ajustan
  de nuevo dentro de cada ronda; no se reutilizan estadísticas de validación.
  Se mantiene la exclusión de `veil-type`, constante en entrenamiento.
- Cada fila obtiene exactamente una predicción fuera del ajuste. Las cinco rondas
  observadas tienen 100 % de exactitud en aprendizaje y validación, con brecha de
  cero puntos porcentuales. La matriz interna agrupa 2.830 comestibles y 2.613
  venenosas, todas acertadas; precision y recall son 100 % para ambas categorías.
- Auditoría básica: cero duplicados exactos de atributos cruzados y ninguna columna
  idéntica a la etiqueta. No equivale a una auditoría completa de fugas o dependencias.
- Control negativo único: se desordenan etiquetas solo del aprendizaje de la primera
  ronda, sin alterar su validación real. Resultado 49,49 %, frente a 51,97 % de la
  referencia que predice la categoría mayoritaria del aprendizaje. No se presenta
  como un contraste estadístico de permutaciones ni como evaluación externa.
- El bloque muestra tablas, gráficos y huellas SHA-256 de dataset, módulo y lock
  de dependencias. La matriz de test previamente guardada se conserva; no se vuelve
  a calcular para este diagnóstico. Datos de desarrollo ya observados no se presentan
  como independientes del proceso de trabajo.

### Decisión final

Random Forest se elige para clasificar las categorías conocidas del estudio, no
como ganador del clustering. Los resultados de test guardados son exactitud,
precision y recall del 100 %, con 1.378 comestibles y 1.303 venenosas, sin errores.
El diagnóstico no muestra brecha interna de sobreajuste; no garantiza ausencia de
fallos futuros, otras fugas posibles ni generalización a especies o poblaciones nuevas.
No hay validación externa, despliegue ni seguridad de consumo demostrada.

Se retiraron el sistema híbrido, su código y pruebas específicas por petición del
usuario: no mejoraba la exactitud interna y remitía 426 de 1.361 filas a revisión.
Se conserva únicamente la decisión histórica, no una guía para usarlo. Las entradas
anteriores del registro reflejan el estado de aquel experimento y no los archivos
actuales. Validar datos de entrada puede seguir siendo útil; no se declara inútil
cualquier estrategia de abstención.

### Verificar el diagnóstico y las conclusiones

1. Rama local `feat/mushrooms-eda`, versión indicada al inicio. Recursos: `.venv`, `uv.lock`,
   notebook, CSV de setas, `scripts/mushroom_validation.py`, verificador y
   `tests/test_mushroom_validation.py`. No requiere servicios, datasets o modelos externos.
2. Abrir **Diagnóstico de sobreajuste de Random Forest** y **Conclusiones finales
   del estudio de setas** en el notebook, y **Conclusiones verificadas del estudio
   de setas** en README. Revisión solo de lectura: distinguir las 5.443 filas de
   entrenamiento del diagnóstico y las 2.681 filas de test del resultado guardado.
   Debe quedar clara la elección de Random Forest, la retirada del híbrido y los límites.
   El control negativo explica por qué se mezclaron solo las etiquetas de las 4.354
   filas de aprendizaje de la primera ronda, conservando atributos y validación.
   Su tabla compara 1.089/1.089 aciertos con etiquetas correctas y 539/1.089 con
   etiquetas desordenadas. El 49,49 % es exactitud total de esa validación, no recall
   de venenosas ni una prueba de ausencia de todas las fugas o de sobreajuste.
3. Ejecutar las pruebas locales:
   ```bash
   .venv/bin/python -m unittest discover -s tests -v
   ```
   Esperado y comprobado: 11 pruebas correctas con datos sintéticos. Verifican
   asignación de filas, métricas, clones de preprocesado, duplicados, entrada de la
   etiqueta, alineación, reproducción y bloqueo de evaluación de test junto al diagnóstico.
   Consumen CPU local y pueden crear cachés Python, sin cambiar CSV ni servicios externos.
4. Ejecutar la integración del notebook:
   ```bash
   .venv/bin/python scripts/verify_mushrooms_preparation.py --include-overfit
   ```
   Esperado y comprobado: mensajes `OK`, cinco rondas, métricas y matriz internas,
   control negativo y gráficos. Ejecuta los bloques previos, usa CPU/memoria local
   e inicia un kernel temporal. No guarda el notebook, no modifica CSV ni vuelve
   a evaluar test; preserva las salidas guardadas de la línea base.
5. Para guardar las salidas locales se puede añadir `--save-outputs`. Esa opción
   sí modifica el notebook. `--include-overfit --include-test-evaluation` se rechaza
   expresamente. En VS Code, «Ejecutar todo» sí ejecutaría test: para verificar este
   cierre preferir el comando anterior. Reiniciar el kernel elimina además los
   objetos antiguos del prototipo retirado que pudieran quedar en una sesión abierta.
6. Si falla una comprobación o los resultados cambian, conservar la salida y revisar
   versiones y datos; no retocar el modelo para forzar el 100 % documentado. Los
   resultados son evidencia local, no una garantía de uso real. No se autorizan
   commits, publicación ni decisiones de consumo por ejecutar estas comprobaciones.

Las conclusiones de este cierre corresponden a setas; tarjetas tiene su propio
cierre en la primera parte de esta guía. Las extensiones opcionales no se presentan
como completadas. No
hay entrenamiento automático, artefacto de modelo promovido, CI o monitorización
de producción añadidos; el trabajo permanece como estudio educativo reproducible.
