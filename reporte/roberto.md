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

[ESCRÍBELA TÚ, Roberto. 5-10 renglones con tus palabras. Ideas para guiarte:
- ¿Qué aprendiste de programar el análisis (promedios con `for`, leer un CSV, graficar)?
- ¿Qué se te complicó (por ejemplo, las funciones con `def` y `main`, coordinar al equipo, Git) y cómo lo resolviste?
- ¿Qué te sorprendió de los datos de La Liga?
- ¿Cómo te sirve esto para algo tuyo (por ejemplo, analizar las ventas de tu negocio o tus datos de trading)?]
