# Propuesta para revisión del equipo
Base revisada: e585a1d. Requiere aprobación de Nicolás antes de integrar a main. Esta revisión evalúa las instrucciones y el reparto. El funcionamiento con el CSV definitivo se debe comprobar.

## Qué conservar y qué corregir
DIVISION.md y las cinco guías individuales ofrecen una arquitectura aprovechable: lector común, tres submenús, funciones compartidas, exportación y prueba en otra computadora. La asignación por archivos deja sin garantizar el trabajo individual solicitado. Cinco tipos de gráfica en el menú y una estadística configurable global no acreditan las aportaciones de cinco personas.

Cada persona desarrolla una pregunta propia sobre los datos reales: identifica al menos dos columnas, calcula una estadística cruzada, produce un resumen, implementa dos gráficas e incorpora un parámetro que el usuario pueda variar. Registra su código, resultados, interpretación, prueba y reflexión. En total: cinco estadísticas cruzadas, cinco resúmenes, diez gráficas y cinco opciones configurables. Se pueden reutilizar funciones y tipos de gráfica.

## Responsabilidades propuestas
| Persona | Responsabilidad de equipo | Análisis individual propuesto, sujeto al CSV |
|---|---|---|
| Nicolás | Dirige las preguntas, valida la interpretación de resultados y la evidencia de los cinco análisis, integra el PDF y aprueba la versión final. | Investigar la diferencia más relevante entre grupos y comprobar si cambia al modificar el filtro. |
| Roberto | Dirige la integración técnica, conecta los cinco análisis a los tres submenús, verifica los archivos generados y prueba el ZIP desde cero. | Analizar cómo cambia un indicador entre periodos o grupos seleccionables. |
| Bruno | Selecciona con el equipo el CSV, documenta columnas, unidades y datos faltantes. | Comparar la cobertura de una medición por categoría y explicar su efecto en las conclusiones. |
| Evan | Verifica las fórmulas con un cálculo independiente. | Analizar la relación entre dos variables numéricas para un grupo seleccionable. |
| Isa | Integra los resúmenes, la exportación de hallazgos y la tabla de pruebas. | Identificar qué categorías concentran un indicador y cómo cambia el ranking al variar N. |

Primero elijan un CSV real que permita cinco preguntas distintas. Uno puede bastar. Acuerden columnas y parámetros antes de programar. Cada integrante implementa su análisis en funciones propias que llaman a las utilidades existentes. Los responsables de los módulos conectan esas funciones a los menús. Así evitan cinco implementaciones del lector o cinco personas editando el mismo menú. Prioricen la cobertura individual antes de invertir tiempo en otro CSV, más tipos de gráfica o algoritmos opcionales.

## Evidencia para Canvas
- Para cada opción del menú y submenús, registrar entrada, resultado esperado, resultado obtenido y responsable. Para cada análisis, probar al menos dos valores de su parámetro y verificar los valores sobre una muestra conocida.
- Roberto verifica estándares de programación, funciones, condicionales, ciclos for y while, lectura y escritura de texto y listas de listas. Nicolás documenta el uso correcto de al menos el 80% de los temas, incluidos los tipos, operadores, librerías y estructuras utilizados, y explica la investigación e implementación de lectura y gráficas.
- PDF: portada, introducción, marco teórico, objetivos, desarrollo y descripción de las opciones y código por persona, análisis de resultados, reflexión y conclusión individual, conclusión grupal, desglose real del trabajo. La ponderación publicada es 15% funcionamiento y 85% reporte y uso correcto de temas.
- Bono 1: generar desde Python un TXT con cinco o más hallazgos interpretados con valores calculados sobre el CSV real. Exportar filas o una tabla genérica por sí solo no demuestra conclusiones. Bono 2: guardar al menos tres gráficas y comprobar que abren. Se pueden hacer ambos. Opción 1: 40 en actividad/quiz más bajo o 10 en medio término. Opción 2: 60 o 10 respectivamente. Al final de las conclusiones anotar el destino acordado por todo el equipo. Canvas no detalla cómo acumula los bonos.
- Viernes 4 de diciembre, 23:59: programa y archivos necesarios, ZIP si son más de cuatro, PDF separado sin comprimir.

## Para quienes revisen
Contrasten cada requisito con las páginas de [descripción](https://experiencia21.tec.mx/courses/697959/modules/items/45294404) y [entrega](https://experiencia21.tec.mx/courses/697959/modules/items/45294405). Señalen requisito, archivo o sección que lo demuestra y corrección sugerida. Nicolás decide la integración final.
