# Aportación de Roberto Ochoa Silva (A01985980)

**Qué hice en el proyecto.** Coordiné al equipo y organicé el repositorio en GitHub con la división del trabajo y las instrucciones de cada integrante. Me encargué del menú principal (`main.py`) y de las funciones de apoyo (`utils.py`), de integrar las partes de todos, de mi análisis de goles de local contra visitante y de preparar la entrega. Usé IA (Claude) como apoyo para organizar el proyecto y generar parte del código, que después revisé y probé.

## Análisis de Roberto: goles de local vs. visitante

**Pregunta:** ¿Los equipos meten más goles jugando en casa o de visita?

**Columnas:** `goles_local` y `goles_visitante`. **Cruce:** comparo el promedio de goles por partido de las dos columnas y calculo cuánto más anota el local, en porcentaje.

**Resultados:**

| Temporada | Partidos | Goles del local por partido | Goles del visitante por partido | Ventaja del local |
|---|---:|---:|---:|---:|
| 2022-23 | 380 | 1.46 | 1.06 | +37.6% |
| 2023-24 | 380 | 1.48 | 1.16 | +27.9% |

Salida del programa (menú 6 → 1, las dos temporadas):

![Consola](img/roberto_consola.jpg)

| 2022-23 | 2023-24 |
|---|---|
| ![Gráfica 2022-23](img/roberto_grafica_2022.png) | ![Gráfica 2023-24](img/roberto_grafica_2023.png) |

**Interpretación:** En las dos temporadas el equipo local anotó más goles que el visitante, lo que confirma la llamada "ventaja de jugar en casa". En 2022-23 el local metió 37.6% más goles, pero en 2023-24 la ventaja bajó a 27.9%. La baja no se debe a que los locales anotaran menos (casi no cambiaron, de 1.46 a 1.48), sino a que los visitantes mejoraron, de 1.06 a 1.16 goles por partido. Con estos datos solo podemos describir la diferencia; no sabemos la causa exacta (afición, cansancio por viajar, conocer la cancha).

**Cómo lo hace el programa:** La función `analisis_roberto` de `src/analisis.py` recibe la temporada como una tupla `(nombre, encabezados, matriz)`. Con la función `col` encuentra la posición de cada columna y con `datos.obtener_columna` saca los goles del local y del visitante en dos listas. La función `promedio` recorre cada lista con un ciclo `for`, suma los valores y divide entre la cantidad de partidos. Después calcula la ventaja con `(promedio_local - promedio_visita) / promedio_visita * 100` y arma la frase con el resultado. Si se pide la gráfica, usa `plt.bar` de Matplotlib con dos barras (local y visitante), le pone título y etiqueta del eje Y, y la guarda como PNG en `salidas/graficas/` con `plt.savefig`.

## Mi conclusión individual

En este proyecto apliqué lo que aprendimos de funciones y, con ayuda de IA, investigué cómo leer archivos CSV en Python; así conocí la librería csv, que es la que usamos para leer los datos. Con las librerías csv, matplotlib, math y os creamos el programa, y con las funciones aplicamos la programación modular, para que cada función haga una tarea específica. Usamos ciclos while y for para que las estadísticas se calcularan con puro código y de forma automática, sin hacerlas a mano. Lo que más se me complicó fue juntar lo que ya sabía hacer con lo nuevo: fusionar todas las operaciones que ya dominaba con sacar los datos de un archivo CSV para que funcionaran juntas. Mi parte fue calcular el promedio de goles del equipo local contra el visitante y la diferencia en porcentaje, y con eso comprobé que sí existe la ventaja de jugar en casa. Me llevo todo esto para futuros proyectos de programación y para los retos que se me presenten en mi carrera.
