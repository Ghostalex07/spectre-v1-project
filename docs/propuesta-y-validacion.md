# Propuesta original y respuesta del profesor

## 1. Propuesta original

Tema: Spectre V1: ejecución especulativa, predicción de saltos y canales laterales en caché

Explicación

Los procesadores modernos usan la predicción de saltos y la ejecución fuera de orden para ejecutar instrucciones antes de saber si pertenecen al flujo definitivo del programa. Si la predicción falla, los resultados se descartan y se restaura el estado arquitectónico (registros y memoria visibles para el programa). Sin embargo, algunos efectos microarquitectónicos, como las líneas cargadas en la caché, pueden permanecer.

Spectre V1 aprovecha esta diferencia: una comprobación de límites mal predicha permite ejecutar transitoriamente un acceso fuera de rango, cuyo rastro en la caché puede inferirse midiendo tiempos de acceso.

Pregunta de investigación: ¿Cómo provocan la predicción de saltos y la ejecución especulativa una filtración de información observable a través de la caché, y qué eficacia y coste en rendimiento tienen las mitigaciones de Spectre V1 en distintos procesadores?

Objetivos

Objetivo general: explicar cómo la ejecución especulativa, un mecanismo de optimización legítimo del procesador, puede utilizarse para inferir información a través de la caché, y medir el coste de las principales mitigaciones.

Objetivos específicos:
- Describir los mecanismos de predicción de saltos, ejecución especulativa y caché que intervienen en Spectre V1.
- Reproducir y analizar experimentalmente el canal lateral en un entorno controlado.
- Evaluar la eficacia y el sobrecoste de las mitigaciones LFENCE y enmascarado de índices en distintos procesadores.

Alcance
- Fundamentos arquitectónicos: pipeline, ejecución fuera de orden, predicción de saltos y recuperación ante fallos, jerarquía de caché, y estado arquitectónico frente a microarquitectónico.
- Funcionamiento de Spectre V1: comprobación de límites, entrenamiento del predictor, ejecución transitoria y canal lateral Flush+Reload, analizados sobre un ejemplo mínimo en C y su ensamblador.
- Mitigaciones de V1: barreras de especulación (LFENCE) y enmascarado de índices.
- Experimentación: medición del canal lateral y evaluación de la eficacia y el coste de cada mitigación.
- Fuera de alcance: otras variantes de Spectre, Meltdown y ataques entre procesos o contra el kernel. Las mitigaciones hardware se mencionarán solo como contexto.

Metodología
- Documental: artículo original de Kocher et al. (IEEE S&P 2019), documentación de AMD e Intel sobre ejecución especulativa y documentación del kernel Linux sobre mitigaciones de Spectre.
- Análisis arquitectónico: diagramas del pipeline y del flujo de ejecución transitoria a partir del ejemplo en C y su ensamblador.
- Experimentación: en los procesadores x86-64 de los integrantes, preferentemente sobre Linux. Para cada equipo se documentarán la microarquitectura, el microcódigo, la versión del sistema operativo, el compilador y las mitigaciones activas, ya que pueden influir en los resultados.
  - E1. Latencia de caché: medición con clflush y rdtscp de accesos con acierto y fallo de caché, con histogramas para calibrar el umbral de cada equipo.
  - E2. Prueba de concepto: reproducción de Spectre V1 dentro de un único proceso, a partir del ejemplo del artículo original, con un dato secreto de prueba. Se medirá la tasa de recuperación correcta por byte.
  - E3. Mitigaciones: repetición de E2 con LFENCE y con enmascarado de índices. Se medirá la tasa de recuperación y el sobrecoste de cada mitigación respecto a una versión sin mitigar del mismo bucle de accesos con comprobación de límites.
- Variables: latencia de acceso, tasa de recuperación, sobrecoste relativo, iteraciones de entrenamiento del predictor y microarquitectura.
- Evaluación: tablas y gráficas de eficacia frente a sobrecoste por equipo.
- Hipótesis: ambas mitigaciones reducirán significativamente la filtración, aunque su eficacia y sobrecoste dependerán de la microarquitectura. Se espera que LFENCE tenga un coste mayor que el enmascarado de índices, porque limita la ejecución de todas las instrucciones posteriores, mientras que el enmascarado solo restringe el índice utilizado en el acceso.
- Plan alternativo: no se asume que la filtración pueda observarse en todos los equipos. Si en alguno no se observa, se documentará como resultado comparativo y se realizarán igualmente E1 y la medición de sobrecostes de E3.
- Entorno: todas las pruebas se realizarán en equipos propios y en un entorno controlado.

## 2. Respuesta del profesor

Propuesta validada, tened en cuenta las siguientes observaciones. El tema tiene un muy buen encaje en la asignatura y tanto la delimitación del problema como la metodología están bien planteadas.

Me interesa especialmente que mantengáis el foco en los aspectos microarquitectónicos del procesador y en los compromisos entre rendimiento y seguridad que se derivan de las decisiones de diseño.

Si disponéis de procesadores de distintas generaciones, microarquitecturas o fabricantes, aprovechad esta circunstancia para enriquecer el análisis comparativo.

Prestad especial atención al tratamiento estadístico de las mediciones, a la reproducibilidad de los resultados y a las limitaciones de las conclusiones que podáis extraer. La ausencia de un determinado comportamiento observable no implica necesariamente que este no pueda producirse.

Centrad la experimentación práctica en la caracterización de la caché y en la evaluación del impacto de las mitigaciones sobre el rendimiento, abordando el mecanismo de explotación desde el análisis documental y la simulación conceptual.

Me parece acertado que hayáis contemplado de antemano un escenario en el que los resultados experimentales no confirmen vuestras hipótesis. Esas cosas pasan más veces de las que nos gustaría.
