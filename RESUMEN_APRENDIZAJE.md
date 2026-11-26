# Resumen de aprendizaje y entorno

## Versión local de la entrega de setas

- Rama de setas: `feat/mushrooms-eda`.
- Entorno compartido: commit `fd77987` (`chore: configure reproducible Python environment`).
- El cierre del estudio se identifica por el asunto
  `feat: complete mushroom study and validation`. Para consultar su identificador:
  ```bash
  git log -1 --oneline --grep='^feat: complete mushroom study and validation$' feat/mushrooms-eda
  ```
  Este comando solo lee el historial local. No publica, fusiona ni modifica archivos.
- Tarjetas se desarrollará en una entrega separada; este cierre no modifica su notebook.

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
  El notebook de tarjetas todavía no se ha completado.

## Comprobar y abrir el proyecto

1. En una terminal, entrar en la carpeta:
   ```bash
   cd /Users/dlf/FactoriaF5/Proyectos/Proyecto5_Clustering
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

Tarjetas de crédito y las extensiones opcionales siguen fuera de este cierre. No
hay entrenamiento automático, artefacto de modelo promovido, CI o monitorización
de producción añadidos; el trabajo permanece como estudio educativo reproducible.
