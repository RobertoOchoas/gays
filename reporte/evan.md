# Aportación de Evan Jáuregui Borbón (A01789468)

**Qué hice en el proyecto.** Me encargué del módulo `estadisticas.py` (las 10 medidas estadísticas calculadas a mano, el ordenamiento por selección y la correlación) y de mi análisis de goles por temporada.

## Análisis de Evan: goles por temporada

**Pregunta:** ¿Qué temporada tuvo más goles por partido, 2022-23 o 2023-24?

**Columnas:** `goles_totales` y `temporada`. **Cruce:** agrupo los goles por temporada y comparo el promedio de cada una.

**Resultados:**

| Temporada | Partidos | Goles totales | Goles por partido |
|---|---:|---:|---:|
| 2022-23 | 380 | 955 | 2.51 |
| 2023-24 | 380 | 1,005 | 2.64 |
| Cambio | | +50 | +0.13 (+5.2%) |

Salida del programa (menú 6 → 3):
```
[Evan] El promedio de goles por partido subió de 2.51 (2022-2023) a 2.64 (2023-2024).
```

![](img/evan_grafica.png)

**Interpretación:** La temporada 2023-24 fue más goleadora: el promedio subió de 2.51 a 2.64 goles por partido, un aumento de 5.2%. Parece poco por partido, pero en 380 partidos son 50 goles más en toda la temporada. Además, como vimos en otros análisis del equipo, el aumento vino sobre todo de los visitantes, que pasaron de 1.06 a 1.16 goles por partido.

**Cómo lo hace el programa:** La función `analisis_evan` de `src/analisis.py` recibe la lista de las dos temporadas. Con un ciclo `for` recorre cada temporada, saca la columna `goles_totales` con `datos.obtener_columna` y calcula su promedio con la función `promedio` (otro `for` que suma y divide). Guarda los nombres y promedios en dos listas y con un `if` decide si el promedio "subió" o "bajó". La gráfica es de línea (`plt.plot`) con una marca por temporada.

## Mi conclusión individual

En este proyecto aprendí a programar paso a paso cálculos como el promedio y la mediana, usando ciclos y sumas en lugar de solo pedir el resultado ya hecho. Lo que más se me complicó fue la mediana, porque hay que ordenar los datos antes y cambia según si la cantidad es par o impar. Se resuelve ordenando la lista por selección y tomando el valor central, o promediando los dos centrales si es par, y probando con listas pequeñas. En mi análisis me llamó la atención que el promedio de goles por partido pasó de 2.51 en 2022-2023 a 2.64 en 2023-2024. Parece poco, pero equivale a unos 50 goles más en la temporada. Me llevo la importancia de comprobar los resultados con otro método, como Excel o una calculadora, algo que me puede servir al analizar datos de laboratorio.
