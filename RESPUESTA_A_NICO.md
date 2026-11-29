# Respuesta a la revisión de Nico (`REVISION_CANVAS.md`, rama `revision-canvas-nico`)

Escrita por Claude a petición de Roberto. Es opinión, no cambia nada del código.

## Lo que sí se toma de tu revisión (gracias, no lo teníamos)
- Entrega **viernes 4 dic, 23:59**. PDF separado y sin comprimir; ZIP solo si son más de 4 archivos.
- **Bono 1:** TXT generado desde Python con 5+ hallazgos interpretados con valores reales del CSV. **Bono 2:** al menos 3 gráficas guardadas que abran (el programa actual ya las guarda en `salidas/graficas/`). Hay que acordar a dónde se aplica el bono y anotarlo en las conclusiones.
- La rúbrica pide **lectura y escritura de archivos de texto** y el uso de al menos el **80% de los temas**.
- **Tabla de pruebas**: entrada, resultado esperado, resultado obtenido y responsable.
- En el reporte va **"descripción de las opciones y código por persona"**, así que la aportación individual tiene que notarse.
- Que nadie integre a `main` sin la autorización del equipo: de acuerdo.

## Tu propuesta de un análisis por persona
Tienes razón en que hoy el programa no deja claro qué hizo cada quien, y eso pega en el desglose y en el "código por persona". Propongo una versión más corta, montada sobre lo que ya existe:
- Una opción nueva en el menú, **"Análisis del equipo"**, con una función por persona (`analisis_bruno`, `analisis_evan`, etc.).
- Cada función responde **una pregunta** sobre el CSV real, tiene **un parámetro** que el usuario puede cambiar (grupo, N, filtro o periodo), imprime el resultado y genera **una gráfica**.
- Cada uno escribe en el reporte su pregunta, su código, sus resultados y su interpretación.
- Esas 5 respuestas pueden alimentar directamente el **TXT del bono 1**.

Lo de 10 gráficas, 5 estadísticas cruzadas y 5 resúmenes completos es más trabajo del que da tiempo antes del viernes. Mejor 5 análisis cortos bien explicados.

## Ojo con simplificar el código
Si se acorta el código con IA, que no se pierda nada de lo que revisa la rúbrica:
- Menú con estadísticas, reportes y gráficas, y sus submenús
- Que el usuario configure la estadística
- Listas, **matrices (lista de listas)**, **tuplas**, if, for, while, funciones
- **Escritura de archivo** (exportar o el TXT de hallazgos)
- Gráficas guardadas en PNG
- Que no truene con entradas raras

Más corto no siempre significa mejor calificación: mientras menos temas use el código, menos se demuestra ese 80%.

## Antes de todo
1. **Elegir el CSV real.** Sin eso, ninguno de los análisis se puede hacer.
2. Revisar qué dice Canvas o el syllabus sobre el **uso de IA**. Nadie lo ha confirmado todavía.
