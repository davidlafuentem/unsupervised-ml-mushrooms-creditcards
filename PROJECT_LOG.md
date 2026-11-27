# Registro conjunto del proyecto

**Autor de los estudios y registro:** David Lafuente —
[@davidlafuentem](https://github.com/davidlafuentem).
Trabajo realizado con **asistencia de IA mediante OpenCode** en código,
documentación, explicaciones, análisis y comprobaciones. Material docente de
[Factoria F5 y sus autores originales](https://github.com/Factoria-F5-madrid/IA-Project-Unsupervised-ML).

## 2026-11-27 — Integración de ambos estudios para entrega conjunta

- Objetivo autorizado: reunir setas y tarjetas en `main` y publicar la entrega
  en un repositorio personal nuevo. No existe `dev`; el remoto docente no se modifica.
- Se prepara la integración en `chore/combine-studies`, en un árbol de trabajo
  aislado. Se conservan los commits de ambas ramas: setas `14aabd5`, tarjetas
  `5df5e1e`, entorno común `fd77987`. No se reescribe historia ni se atribuye
  el material original al autor de los estudios.
- Los notebooks y scripts no compiten por archivos de implementación. Los tres
  conflictos documentales (README, guía y registro) se resuelven reuniendo la
  información de ambos casos, con portada y comprobación de entrega conjunta.
- Se añade autoría y mención explícita a OpenCode a la documentación y las
  portadas de los notebooks. Se mantienen código, resultados y celdas de test.
- Los registros históricos siguientes se conservan desde sus ramas de origen.
  Sus menciones a tareas pendientes, cambios sin commit o separación de entregas
  describen el estado de entonces; no son el estado actual de la integración.
- No hay issue asignado ni automatización de Projects instalada. No se crean
  issues, PR, secretos o infraestructura como efecto incidental de la publicación.
- Comprobaciones ejecutadas en el entorno aislado, con Python 3.12.11 y las
  dependencias de `uv.lock`: `uv sync --locked --python 3.12.11`,
  `uv lock --check --offline` y `uv pip check` correctos (108 paquetes compatibles).
  Once pruebas unitarias correctas. Verificadores de setas con `--include-overfit`
  y tarjetas con `--include-closure` correctos, ejecutados sin `--save-outputs`
  y sin `--include-test-evaluation`: desarrollo reproducido, no reevaluación de test.
- Ambos notebooks válidos y sin salidas guardadas de error; todas sus celdas de
  código, metadatos y resultados coinciden con las ramas de origen. Solo se cambia
  la portada markdown. CSV idénticos a los de `main`; fuentes Python y lock intactos.
- Enlaces locales y anclas referenciadas en la documentación comprobados. Búsqueda
  de patrones habituales de credenciales en 39 blobs del historial sin coincidencias;
  es una comprobación acotada, no una auditoría exhaustiva de seguridad.
- No se añaden una licencia sobre material ajeno, CI ni capacidades de producción.
  Al cerrar esta entrada, se prepara el commit de integración y la publicación;
  no se afirma todavía que el repositorio remoto esté creado o actualizado.

---

# Registro de la entrega de tarjetas

## 2026-11-27 — Preparación de commit e integración local en main

- El usuario autoriza commit de la entrega actual de tarjetas y merge a `main`.
  No existe `dev`; se usa el destino solicitado. `main` es antecesora de la rama
  de tarjetas: integración local prevista por avance directo, sin reescribir historia.
- Se revisan los seis archivos de tarjetas y se reproducen comprobaciones de
  desarrollo sin reevaluar test; sus salidas guardadas deben conservarse.
  No se incluyen cachés, entorno virtual, CSV modificados ni entrega de setas.
- Setas permanece separada en `feat/mushrooms-eda`, `14aabd5`; integrarla es otro
  alcance. El único remoto configurado es el docente de Factoria F5, no el personal.
  No se hará push allí ni se creará/cambiará un remoto sin acordar el destino.
- Esta entrada registra preparación y autorización, no afirma todavía un commit
  o merge ejecutados. Asistencia de IA en revisión y entrega; sin nueva evaluación
  de test ni publicación remota.

## 2026-11-27 — Comprobación final de la referencia educativa

- Referencia fijada en la entrada previa, ejecutada una vez en 1.343 clientes de
  test sin fit, reajuste o selección de candidatos. Se conserva el criterio previo
  no cumplido; elección educativa explícita, no declaración de superioridad universal.
- Test/validación: silhouette 0,252653/0,245686; Davies–Bouldin 1,498178/1,513960;
  Calinski–Harabasz 439,307166/430,530972; distancia cuadrada media al centro
  8,421505/8,391869. Mismo espacio log/PCA siete, poblaciones diferentes. No ARI
  entre particiones distintas ni exactitud sin categorías reales.
- Grupos de test 0/1/2: 415/478/450 clientes. Compras positivas por grupo:
  95,4/38,7/100 %; anticipos: 11,1/92,9/36,4 %. Patrones generales parecidos a
  validación; no validación comercial, temporal/externa ni necesidades confirmadas.
- `--include-test-evaluation --save-outputs` pasó los controles. Huella idéntica
  antes/después de los objetos ajustados; CSV intacto. Test ahora consultado:
  no se modificará configuración para mejorar sus resultados ni se evaluarán
  retrospectivamente otras referencias para elegirlas con ese resultado.
- Notebook, README y guía actualizados con resultado final, explicación de los
  tres entrenamientos adicionales y protocolo de reejecución protegida. Test solo
  con flag explícito; «Ejecutar todo» manual no ofrece esa protección.
- Verificación posterior con `--include-closure --save-outputs` correcta: desarrollo
  reproducido sin reevaluar test y celda/salidas de test idénticas antes/después.
- Se cierra estudio educativo, no despliegue o acción de negocio. Sin nuevos
  commits, push, PR o merge. Asistencia de IA en código, comprobaciones y análisis.

## 2026-11-27 — Referencia fijada antes de consultar test

- El usuario pidió documentar que las tres remuestras son tres entrenamientos
  adicionales, no tres test, y continuar después de la propuesta de configuración
  y la explicación de StandardScaler. Se incorpora la aclaración a guía/notebook.
- Antes de observar test se fija referencia educativa log de ocho importes + escala
  + siete componentes PCA + K-Means tres grupos, 20 arranques, semilla 42. Se
  reutilizan objetos ajustados en 6.265 filas, sin incorporar validación al ajuste.
- Se conserva que el criterio conservador anterior no se cumplió: esta elección
  prioriza consistencia/perfiles de forma explícita, no declara dominancia o utilidad
  comercial demostrada. No se modificará según el resultado de test.
- Se prepara comprobación sobre 1.343 filas, sin fit ni comparación de candidatos,
  con huella de objetos antes/después y celda etiquetada `test-evaluation`.
  Verificadores habituales deben excluirla y preservar sus salidas. Al escribir
  esta entrada previa, la comprobación final aún no se ha ejecutado.

## 2026-11-27 — Cierre interpretativo y patrones de uso

- El usuario pidió conservar la explicación sobre criterio ARI, cambio de perfiles
  y aplicación de negocio, y avanzar al cierre. Se cierra interpretación, sin
  inferir autorización para seleccionar/consultar test ni operar sobre clientes.
- Se amplía la descripción original/17 frente a log/PCA siete: P25, mediana, P75,
  observados/ausentes y porcentajes de ceros/positivos, para cada grupo y atributo.
  Función única `describe_patterns`, sin ajustes o variantes nuevas en este bloque.
- Log/PCA en validación: grupo 0 compras positivas 95,9 %/anticipos 10,4 %; grupo 1
  anticipos 93,2 %/compras 39,2 %; grupo 2 compras 100 %/anticipos 37,4 %. Se documenta
  diversidad interna y rangos centrales, sin inferir necesidades, fraude o beneficio.
- Notebook y guía distinguen observaciones, pregunta de negocio propuesta al cerrar
  y evidencia adicional necesaria. No se presenta esa pregunta como un objetivo
  específico previo ni se transforma la estabilidad en utilidad demostrada.
- `--include-closure --save-outputs` pasó los controles previos y los nuevos:
  cuatro tablas de 51 filas, tamaños, cuartiles, porcentajes y denominadores
  contrastados con originales. El verificador reproduce ajustes ya definidos;
  el análisis descriptivo nuevo no reentrena ni abre otra búsqueda. CSV intacto.
- Se corrigen estados obsoletos del README/guía que todavía presentaban diagnósticos
  ya ejecutados como pendientes; cierre interpretativo enlazado desde README.
  Test y selección explícita de su configuración siguen pendientes, no se declara
  validación final o modelo operativo. Sin commits/publicación; asistencia de IA
  en código descriptivo, comprobaciones, interpretación y documentación.

## 2026-11-27 — Síntesis didáctica y sentido de negocio

- A petición del usuario, se incorpora a la guía la comparación didáctica de los
  puntos 1–5: objetivo, cuatro configuraciones, estabilidad frente a geometría,
  perfiles y alcance de otros métodos. Se enlaza desde el README y se identifica
  el notebook como fuente de cifras, no se crean nuevos resultados experimentales.
- Se explican las tres condiciones conjuntas del criterio previo: mejora peor
  ARI, sí; conserva mediana y silhouette común, no. No se declara cumplimiento ni
  se convierte una prioridad distinta propuesta posteriormente en acuerdo previo.
- Se aclara que log/PCA cambian qué diferencias pesan, por lo que los perfiles
  requieren interpretación según una pregunta de negocio. Los perfiles existentes
  son descriptivos; no equivalen a validación de necesidades o beneficios.
- Se documenta una cadena propuesta de pregunta → perfiles → hipótesis → comparación
  con reglas simples → evaluación autorizada de una intervención. Ejemplos marcados
  como ilustrativos, sin campañas, selección final ni operaciones sobre clientes.
- Revisión documental de cifras contra salidas guardadas y comprobación de huellas
  del notebook, scripts y CSV sin cambios. Sin ejecutar modelos ni evaluar test.
  Asistencia de IA en redacción y contraste; sin commits, publicación o cambios a setas.

## 2026-11-26 — Resultado de la única alternativa logarítmica

- Protocolo previo ejecutado sin cambiar criterios. Pipeline original clonado,
  log1p insertado tras mediana en ocho importes; resto sin log. Tres grupos,
  20 arranques, mismas semillas/remuestras y 17/siete dimensiones. Sin más variantes.
- Lógica de estabilidad reutilizada. En 17 atributos, min/mediana ARI de remuestras:
  original 0,102438/0,975090; log 0,935911/0,949163. En siete componentes:
  0,104451/0,968441 frente a 0,949507/0,958165. Mejora del peor caso, mediana algo menor.
- Silhouette común en los 17 atributos preparados originales de validación:
  0,233889/0,234843 para bases originales 17/siete; 0,115007/0,118177 para log.
  No se comparan silhouette propias como si la geometría fuera idéntica.
- ARI entre bases original/log: 0,134717/0,125357; cambia la segmentación. Tamaños
  log/17: 2.090/2.156/2.019 entrenamiento y 478/436/428 validación. Perfiles originales
  guardados sin trasladar nombres. Siete componentes log: 84,546937 % de su propia
  variación de entrenamiento; no se interpreta como acierto o mayor valor comercial.
- Solo se cumple uno de los tres criterios previos. No se sustituye automáticamente
  la referencia ni se abre otra búsqueda; se conserva el intercambio observado.
  Elegir log por otra prioridad requeriría decisión explícita, no retocar el criterio.
- `--include-log-preparation --save-outputs` pasó: mismo orden/índices de muestras,
  log/medianas/escalas, inversa, predicciones/ARI, espacio común, perfiles y criterios.
  Pruebas sintéticas de cero, columnas intactas y rechazo de negativos correctas.
  CSV y preparación original intactos. Notebook, guía y README actualizados.
- Pendiente acordar referencia y comprobación final en test; sin usar test para
  desempatar. Sin commits, publicación ni cambios a setas. Asistencia de IA en
  código, contrato previo, comprobaciones e interpretación de resultados.

## 2026-11-26 — Protocolo previo de la alternativa logarítmica

- El usuario eligió una última comparación acotada de preparación. Una alternativa:
  mediana → log1p de ocho atributos monetarios → escala, sin recortar/eliminar filas.
  Definición de atributos en `LOG_AMOUNT_COLUMNS`; transformación después de imputar.
- Mantener tres grupos, 20 arranques, semillas y mismas remuestras; comparar 17
  atributos y siete componentes, sin volver a buscar número de grupos/dimensiones.
  Reutilizar lógica de estabilidad y comparar geometría también en un espacio común.
- Criterio comunicado antes de observar resultados: en 17 atributos, mejorar peor
  ARI de remuestras, no empeorar mediana ni silhouette de validación en el espacio
  original. Si hay intercambio, no elegir automáticamente ni abrir otra búsqueda.
  No es una garantía de producción; favorece conservar la geometría de referencia.
- Bloque aún sin ejecutar al escribir este protocolo; sin test ni nueva publicación.

## 2026-11-26 — Isolation Forest y fin de bloques de desarrollo

- Continuación autorizada para rareza exploratoria. Fuente compartida
  `detect_unusual`: 17 atributos, 6.265 filas de entrenamiento, 200 árboles,
  máximo 256 filas por árbol, semilla 42, umbral del 2 % fijado antes del cálculo.
  Validación recibe modelo/umbral sin reajuste; test no participa.
- Señalados: 126/6.265 en entrenamiento (2,011173 %) y 27/1.342 en validación
  (2,011923 %). No es precisión ni tasa de fraude. Medianas descriptivas entre
  señalados/no señalados: compras 8.420,705/341,37; límite 11.500/3.000. Sin causa
  individual demostrada ni interpretación de rareza como error/impago/fraude.
- Se guardan scores, decisiones y señales por índice, perfiles originales, cinco
  ejemplos de entrenamiento y gráfico PCA 2D; no se eliminan o cambian registros.
  Sin comunicaciones ni decisiones sobre clientes. Estabilidad y umbral operativo
  del detector no validados.
- `--include-isolation --save-outputs` pasó controles de modelo, puntuaciones,
  umbral de entrenamiento, índices, ejemplos y perfiles. CSV intacto; salidas
  guardadas. Notebook, README y guía actualizados.
- Bloques principales de desarrollo implementados. Queda fijar configuración,
  acordar evaluación final en test y cierre. No se espera estabilidad perfecta
  para evaluar test; la sensibilidad pendiente a extremos/otras preparaciones se
  debe declarar si se cierra aquí. Asistencia de IA en implementación y análisis;
  sin test, nuevos commits ni publicación.

## 2026-11-26 — Interpretación de perfiles de tarjetas

- Continuación solicitada. Medias y recuentos observados desde atributos originales;
  se reutilizan medianas y tamaños ya calculados. Dos K-Means, entrenamiento y
  validación; sin reajuste de modelos en este bloque ni modificación de originales.
- Fuente compartida `profile_means`. Heatmap centrado/escalado con las tres medias
  de grupo de entrenamiento, igual peso por grupo; misma referencia para validación,
  no confundida con StandardScaler ni la media global de clientes.
- Nombres descriptivos en 17 atributos: anticipos elevados (grupo 0), compras
  elevadas (1), menor saldo/límite (2). Tablas del notebook respaldan los nombres;
  medias y medianas se distinguen explícitamente. IDs cambian en la versión PCA.
- Gráfico inspeccionado: patrones generales similares entre entrenamiento y
  validación; no prueba estabilidad ante remuestreo ni corrige la muestra desfavorable.
  Hipótesis comerciales limitadas a revisión, sin comunicaciones ni cambios a clientes.
- `--include-profiles --save-outputs` pasó: estadísticas contra originales, ausentes,
  medianas reutilizadas y referencias del heatmap; CSV intacto y salidas guardadas.
  README y guía actualizados. Próximo bloque Isolation Forest; sin test, commits
  ni publicación. Asistencia de IA en implementación, comprobaciones e interpretación.

## 2026-11-26 — Visualización PCA/t-SNE de tarjetas

- Continuación solicitada. Misma muestra de 2.000 clientes e índices de DBSCAN;
  t-SNE recibe 17 atributos preparados, sin grupos ni validación/test. Dos
  dimensiones, perplexity 30, inicio PCA, tasa automática, 1.000 iteraciones máximas
  y semilla 42; sin buscar una configuración visualmente más atractiva.
- Fuente compartida `project_tsne`; colores añadidos después desde K-Means de
  tres grupos sobre los 17 atributos y todo entrenamiento. Muestra: 337 azules,
  274 naranjas y 1.389 verdes. PCA usa las mismas observaciones y colores.
- Gráfico inspeccionado: azul principalmente arriba, naranja a la derecha y verde
  extendido en varias zonas, con mezcla local. No se convierten islas en grupos
  verdaderos ni se atribuye significado monetario a sus ejes o distancias lejanas.
- `--include-tsne --save-outputs` pasó: dimensiones, índices, configuración, finitud
  y correspondencia de colores con el modelo real; CSV intacto. Gráfico guardado
  e inspeccionado. Guía y README actualizados con límites y procedimiento.
- Una sola semilla/configuración; sin estabilidad del mapa, transform para nuevos
  clientes ni clustering en t-SNE. No corrige sensibilidad de K-Means. Próximo
  bloque perfiles en atributos originales. Asistencia de IA en código, pruebas
  e interpretación; sin test, nuevos commits ni publicación.

## 2026-11-26 — DBSCAN, radios y cobertura

- Continuación solicitada. Alcance: sensibilidad inicial de DBSCAN, misma muestra
  aleatoria de 2.000 clientes de entrenamiento en 17 atributos/siete componentes.
  Preparación existente, distancia euclídea, `min_samples=10` y radios definidos
  previamente como percentiles 50/75/90 de distancia al décimo punto contando propio.
- Fuente compartida `compare_dbscan`. Atributos: grupos 1/2/1, ruido 761/299/96;
  PCA: grupos 2/1/1, ruido 772/309/99. Casos de dos grupos: tamaños 1.696/5 y
  1.216/12; cobertura 85,05 % y 61,40 %; silhouette sin ruido 0,332446/0,349242.
- Se preservan grupos pequeños y ruido en el informe; métricas `NaN` cuando solo
  hay un grupo. No se comparan poblaciones retenidas distintas como equivalentes
  ni se declara superioridad sobre modelos de 6.265 filas. No se interpreta ruido
  como fraude, error o impago ni se eliminan filas originales.
- `--include-dbscan --save-outputs` pasó: muestra/índices, vecinos/radios,
  ruido/cobertura, núcleos/borde y métricas sin ruido. CSV intacto, curvas guardadas.
  Sin validación inventada: DBSCAN no dispone de predict nativo.
- Notebook, README y guía actualizados. Una muestra y seis configuraciones no
  prueban estabilidad ni imposibilidad de otros grupos. Próximo bloque t-SNE.
  Asistencia de IA en código, comprobaciones y explicación; sin test, commits ni publicación.

## 2026-11-26 — Comparación Ward/GMM y dendrograma

- Continuación solicitada tras aclarar que test se reserva hasta cerrar decisiones,
  no hasta obtener métricas favorables. Alcance: Ward/GMM frente a K-Means y árbol,
  sin DBSCAN ni test. Tres grupos, mismas 6.265 filas y dos espacios (17/siete).
- Función compartida `compare_algorithms`; K-Means reutilizado. Ward euclídeo;
  GMM con covarianza completa, cinco arranques, semilla 42 y regularización `1e-6`.
  Silhouette en las mismas 1.500 filas; otras métricas en todo entrenamiento.
- Silhouette K-Means/Ward/GMM: 0,258428/0,161992/0,118879 en atributos;
  0,289524/0,213808/0,116810 en PCA. Las otras métricas también favorecen K-Means
  en estos ajustes. Validación sin reajuste K-Means/GMM: 0,233889/0,107316 y
  0,269138/0,106661. Ward no tiene predict; se declara ese límite.
- GMM converge en 20/30 iteraciones; no implica calidad garantizada. Sin optimización
  ni estabilidad equivalente de todos los algoritmos, ni ganador universal. Se
  conserva la limitación de estabilidad ya observada para K-Means.
- Dendrograma de muestra aleatoria de 500 clientes, semilla 42, PCA siete y Ward,
  truncado a 20 ramas; línea ilustrativa de tres ramas, no número óptimo probado.
- `--include-algorithms --save-outputs` pasó: métricas/modelos, convergencia y árbol;
  CSV intacto, salidas guardadas. README y guía actualizados. Próximo bloque DBSCAN.
  Asistencia de IA en código, comprobaciones y explicación. Sin commits ni publicación.

## 2026-11-26 — Soluciones alternativas en la remuestra 21

- Continuación solicitada. Alcance: diagnóstico de inicializaciones y perfiles de
  la muestra desfavorable, sin test ni otros algoritmos. Misma preparación fija,
  5.012 filas en el mismo orden y tres grupos. Diez variantes, ocho ajustes nuevos.
- Otras semillas y 100 arranques mantienen ARI/base cercano a 0,10. Desde centros
  base se obtiene ARI 0,985682 en atributos y 0,974243 en PCA, pero con inercia
  aproximadamente 0,49 %/0,65 % mayor que la menor encontrada en el mismo espacio.
  No se declara mínimo global ni se fuerza una solución para recuperar estabilidad.
- Cruces base/variante y perfiles por medianas guardados sobre los 1.342 clientes
  de validación. Evidencian perfiles distintos; no prueban una causa ni utilidad
  comercial. La muestra se seleccionó para diagnóstico tras observar el cambio;
  no representa una estimación de frecuencia de ese comportamiento.
- `--include-solutions --save-outputs` pasó: configuración, índices, predicciones,
  objetivos, ARI y perfiles contra objetos reales. CSV intacto. Guía y README
  actualizados; no se altera setas ni el entorno compartido.
- Propuesta de siguiente paso: comparación prevista de algoritmos, conservando
  K-Means como exploratorio y las limitaciones pendientes sobre extremos/preparación.
  Sin selección final, test, nuevos commits ni publicación. Asistencia de IA en
  código, interpretación y comprobaciones.

## 2026-11-26 — Control de recalculación de preparación

- Continuación solicitada para separar preparación fija/recalculada. Se reutilizan
  las mismas remuestras y orden de filas; seis nuevos K-Means con preparación fija,
  tres grupos, 20 arranques, semilla 42. Rama recalculada reutilizada del diagnóstico
  anterior. La preparación fija conoce todo entrenamiento: control diagnóstico,
  no evaluación de un recorrido aprendido exclusivamente con cada remuestra.
- Remuestra 21: ARI fija/base 0,103312 en atributos y 0,106080 en PCA; ARI
  fija/recalculada 0,989810 y 0,994178. La caída persiste sin recalcular. No se
  atribuye a filas extremas concretas ni se descarta sensibilidad de la optimización.
- Otras muestras con preparación fija: ARI/base 0,948268–0,958809. Tres grupos sigue
  siendo candidato exploratorio; sin selección final ni cambio de datos para
  mejorar resultados. Próximo diagnóstico propuesto: soluciones/perfiles e
  inicializaciones adicionales de la muestra 21, sin abrir test.
- `--include-sensitivity --save-outputs` pasó los controles: índices/orden, modelos,
  predicciones, inercia y ARI; CSV intacto. Notebook, README y guía actualizados.
  Asistencia de IA en implementación, explicación y comprobaciones. Sin commits,
  publicación, otros algoritmos ni evaluación en test.

## 2026-11-26 — Semillas, remuestras y validación de K-Means

- Autorizado continuar con el diagnóstico antes de consultar test. Dos semillas
  alternativas con preparación fija y tres remuestras sin reemplazo del 80 %
  (5.012 filas), reaprendiendo preparación/PCA, para tres grupos en ambos espacios.
- Implementación compartida `validate_stability`; mediana/escala se clonan desde
  su definición única. Siete componentes y tres grupos se mantienen fijos. Todos
  los ARI comparan predicciones sobre los mismos 1.342 clientes de validación con
  la base de entrenamiento completo y semilla 42, no con categorías reales.
- Semillas: ARI 1 en atributos y aproximadamente 0,9975 en PCA. Remuestras 7 y 42:
  ARI 0,9684–0,9823; remuestra 21: 0,102438 y 0,104451, con grupos menores de 36/37
  clientes frente a 190/194 base. No se declara robustez ni se elimina esa muestra.
- Validación base: silhouette 0,233889/0,269138. Distancias cuadradas medias al
  centro no muestran aumento grande frente al ajuste, pero no descartan la
  inestabilidad ni prueban generalización. Perfiles descriptivos por mediana y
  tamaños guardados sin inferir riesgo o rentabilidad.
- Verificador con `--include-stability --save-outputs` pasó controles de índices,
  preparación por remuestra, predicción, ARI, distancias y perfiles. Se corrigieron
  avisos de nombres de columnas en las comprobaciones, preservando las entradas
  con nombres cuando el estimador los requiere; no se silencian avisos globalmente.
- Notebook, README y guía actualizados con resultados y límites. Próximo diagnóstico
  propuesto: distinguir efecto de remuestrear de reaprender preparación y revisar
  extremos. Sin test, otros algoritmos, commits ni publicación. Asistencia de IA
  en implementación, interpretación y comprobaciones.

## 2026-11-26 — Comparación inicial K-Means

- Continuación solicitada tras la revisión de PCA. Alcance: primera comparación
  de cantidades de grupos en tarjetas; sin otros algoritmos ni evaluación en test.
- Fuente compartida `scripts/creditcard_clustering.py`: 22 ajustes, de 2 a 12 grupos,
  20 inicializaciones y semilla 42, en 17 atributos y siete componentes PCA.
  Silhouette en las mismas 1.500 filas; otras métricas en las 6.265 de entrenamiento.
- Tres grupos maximiza silhouette entre los examinados: 0,258428 y 0,289524,
  respectivamente. Tamaños menor/mayor: 844/4.308 y 848/4.309. No se declara ganador
  entre espacios ni modelo final. Faltan estabilidad, validación y perfiles.
- Verificador `--include-kmeans --save-outputs` ejecutado correctamente: comprueba
  preparación/PCA, índices, modelos, centros, inercia, tamaños y convergencia.
  CSV intacto; salida del notebook guardada. Guía de comprobación añadida.
- Asistencia de IA en código, explicación y comprobaciones. Sin commits ni acciones
  remotas en tarjetas; el trabajo de setas permanece separado.

## 2026-11-26 — Claridad de la explicación de PCA

- Ajuste documental del notebook, README y guía: componentes derivadas frente a
  atributos originales, ejes del gráfico y valores de cada cliente. Se aclara que
  mostrar dos componentes no muestra la variación de las siete conservadas.
- Comprobación documental: celdas de código y salidas guardadas sin cambios,
  mediante huellas SHA-256 antes/después; formato del notebook válido. No se
  reentrenan modelos ni se reevalúa test. Revisión de lectura descrita en la guía.
- Cambios locales, con asistencia de IA; sin commit ni publicación.

## 2026-11-26 — Separación y primer EDA

- El usuario pidió continuar con tarjetas, manteniendo explicaciones didácticas,
  revisión crítica y estudio de generalización/estabilidad. Se aclaró que sin
  categorías reales no se pueden calcular precision, recall ni exactitud, y que
  no se inventarán etiquetas para simular una clasificación.
- Eligió entregas separadas. Tras autorizar y crear los dos commits locales previos,
  setas queda guardado en `feat/mushrooms-eda` (`81a130d`) y el entorno común en
  `fd77987`. Esta rama `feat/creditcard-study` nace de ese entorno, sin copiar el
  estudio de setas. `main` no se modifica; sin push, merge, PR ni cambios remotos.
- Alcance comunicado de este bloque: carga, separación y EDA, sin preparación ni
  modelos. No hay issue asignado ni automatización de Projects configurada; no se
  declara ninguna transición remota ni se instala infraestructura fuera del alcance.
- Carga de `data/credit_card.csv`: 8.950 filas, 17 atributos numéricos, identificadores
  únicos y cero duplicados completos. Se fija semilla 42 y separación aproximada
  70/15/15: 6.265 entrenamiento, 1.342 validación y 1.343 test.
- La revisión inicial global ya observó conteos y rangos; se declara esa limitación.
  Las distribuciones y gráficos nuevos usan solo entrenamiento. El CSV y los datos
  en cada partición permanecen sin imputar ni corregir; no se ajusta ningún modelo.
- Entrenamiento: un ausente en `CREDIT_LIMIT`, 233 en `MINIMUM_PAYMENTS`, sin
  constantes, duplicados exactos de atributos, infinitos o negativos. Histogramas
  inspeccionados: colas hacia importes altos; se explican intervalos, recuentos y
  ausentes para evitar interpretar la primera barra como todos ceros.
- Cinco filas de entrenamiento presentan `CASH_ADVANCE_FREQUENCY > 1`, máximo
  1,166667; el máximo global observado antes fue 1,5. No se recortan ni se declaran
  erróneas sin confirmar definición. Divisa y unidad de `TENURE` no se dan por verificadas.
- Se retiraron conclusiones anticipadas de la plantilla sobre nube continua,
  superioridad de DBSCAN como detector y perfiles VIP/riesgo/fraude. Permanecen como
  tareas pendientes; no se presentan nombres comerciales ni beneficios sin evidencia.
- Protocolo previsto antes de modelos: K-Means de 2 a 12, semillas 42/7/21,
  geometría, tamaños, remuestras y validación según capacidad de cada método.
  No se garantiza ausencia de underfitting/overfitting ni se usa ARI como acierto
  frente a etiquetas inexistentes. Sus límites figuran en el notebook y la guía.
- `scripts/verify_creditcard_eda.py --save-outputs` correcto: ejecuta las celdas
  reales, comprueba esquema, separación, datos preservados y ausencia de ajustes;
  genera histogramas y guarda las salidas locales. Sin prueba de modelos o de test.
- Fuentes: notebook para comportamiento y salidas; `RESUMEN_APRENDIZAJE.md` para
  protocolo y verificación, enlazado desde README. Asistencia de IA en código,
  revisión y explicaciones. No se ha evaluado comprensión independiente del usuario.
- Cambios de tarjetas sin commit; no se reutiliza la autorización anterior para
  hacer nuevos commits. Siguiente paso: preparación, tras revisar hallazgos y dudas.

## 2026-11-26 — Mediana y escalado de tarjetas

- Continuación solicitada. Alcance comunicado: preparación, sin PCA ni clustering.
  Se preserva el trabajo previo en `feat/creditcard-study`; sin nuevos commits.
- Revisión semántica: el acceso directo a la página de Kaggle no devolvió contenido
  útil; la búsqueda recuperó su diccionario publicado. `CASH_ADVANCE_FREQUENCY`
  se describe como frecuencia sin fórmula ni intervalo explícito para esa columna.
  No basta para confirmar valores >1 o declararlos errores; se conservan y se
  documenta sensibilidad futura en desarrollo. No se recortan ni se convierten en nulos.
- Único `Pipeline` en el notebook: mediana y StandardScaler, ajustado con las
  6.265 filas de entrenamiento y 17 atributos sin `CUST_ID`. Val/test solo se
  transforman. Se explica la diferencia entre aprender parámetros y aplicarlos,
  así como entre importe original y coordenada estandarizada sin unidades monetarias.
- Medianas de entrenamiento verificadas: `CREDIT_LIMIT` 3.000 y
  `MINIMUM_PAYMENTS` 311,094615. Entradas preparadas: 6.265/1.342/1.343 filas por
  17 atributos, sin ausentes ni infinitos y con índices conservados. Originales y CSV intactos.
- Diagnóstico crítico: magnitud estandarizada máxima en entrenamiento 30,4480.
  El escalado no elimina extremos ni hace normal la distribución. No se borran
  filas ni se interpreta tres desviaciones como error. La calidad de segmentos y
  la sensibilidad a escala/ausencia/frecuencia siguen pendientes de comprobar.
- Verificador ampliado con `--include-preparation`: ejecución con salidas guardadas
  correcta. Verifica único ajuste sobre entrenamiento, medianas, media/varianza,
  inversa, valores observados y prueba sintética con ausente/extremo sin reaprender.
  Las comprobaciones son técnicas, no precisión de clasificación ni evaluación de clustering.
- Guía y estado del README actualizados; PCA y todos los modelos permanecen pendientes.
  No se calcularon métricas en test ni se añadieron dependencias, servicios o costes.
  Asistencia de IA en fuente, código, comprobaciones y explicación; sin publicación.

## 2026-11-26 — PCA de tarjetas

- Continuación aceptada por el usuario. Alcance comunicado: PCA y lectura de sus
  gráficos, sin avanzar a K-Means. Se corrigió la frase de plantilla que impedía
  supuestamente dibujar pares de atributos: sí pueden dibujarse, pero no las 17
  dimensiones simultáneamente en un plano.
- Un único PCA completo (`svd_solver='full'`) ajustado con `X_train`: 6.265 filas y
  17 atributos imputados/escalados. La visualización reutiliza sus primeras dos
  coordenadas; no se usan validación, test o etiquetas para aprender direcciones.
- Referencia previa del 80 %: se alcanza con siete componentes (81,0633 %). PC1
  conserva 27,5427 % y PC2 20,4641 %; suma 48,0068 %. Se aclara que los porcentajes
  se suman antes de redondear, no miden aciertos y no eligen un número de segmentos.
- Gráfico inspeccionado: concentración central con extensiones y clientes alejados,
  sin islas nítidas en dos dimensiones. No se prueba ausencia de grupos en otras
  direcciones. Se incluye vista completa y zoom en percentiles 1–99 por eje:
  6.021 puntos dentro, 244 fuera del encuadre, todos conservados en el ajuste.
- Se muestran los tres pesos mayores por componente para leer los ejes, sin
  atribuir causalidad. No se modifica `X`, que conserva los 17 atributos de
  entrenamiento. La representación reducida no se adopta aún como óptima para clustering.
- Verificador ampliado con `--include-pca`; ejecución con salidas guardadas correcta.
  Comprueba ajuste de entrenamiento, índices, finitud, ortogonalidad, reconstrucción,
  varianza y referencia del 80 %, además de gráficos. CSV intacto; clustering no ejecutado.
- Notebook, README y guía actualizados; geometría y estabilidad de segmentos siguen
  pendientes. Rama `feat/creditcard-study`, cambios sin commit. Asistencia de IA en
  implementación, comprobaciones y explicación; sin nuevas dependencias o publicación.
---

# Registro histórico del estudio de setas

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
