# Aportación de Bruno Preciado Aceves (A01644431)

**Qué hice en el proyecto.** Me encargué del módulo `datos.py` (lectura del CSV, detección de separador y tipos de columna, filtros y agrupación), de la descripción del dataset de La Liga y del marco teórico, y de mi análisis de tiros por gol.

## Análisis de Bruno: tiros necesarios por gol

**Pregunta:** ¿Cuántos tiros necesitan los equipos de La Liga para anotar un gol? ¿Cambió entre temporadas?

**Columnas:** `tiros_local` + `tiros_visitante` (tiros totales) y `goles_totales`. **Cruce:** divido el total de tiros de la temporada entre el total de goles.

**Resultados:**

| Temporada | Partidos | Tiros totales | Goles totales | Tiros por partido | Tiros por gol |
|---|---:|---:|---:|---:|---:|
| 2022-23 | 380 | 9,357 | 955 | 24.62 | 9.80 |
| 2023-24 | 380 | 9,296 | 1,005 | 24.46 | 9.25 |

Salida del programa (menú 6 → 2):
```
[Bruno] En 2022-2023 hubo 9357 tiros y 955 goles: se necesitaron 9.8 tiros por cada gol.
[Bruno] En 2023-2024 hubo 9296 tiros y 1005 goles: se necesitaron 9.25 tiros por cada gol.
```

| 2022-23 | 2023-24 |
|---|---|
| ![](img/bruno_grafica_2022.png) | ![](img/bruno_grafica_2023.png) |

**Interpretación:** En 2022-23 se necesitaron casi 10 tiros para cada gol y en 2023-24 bajó a 9.25, es decir, los equipos fueron más eficientes. Lo interesante es que se tiró prácticamente lo mismo (alrededor de 24.5 tiros por partido en ambas temporadas), pero se anotaron 50 goles más en 2023-24. La mejora no vino de tirar más, sino de convertir mejor los tiros. Solo alrededor de 1 de cada 10 tiros termina en gol.

**Cómo lo hace el programa:** La función `analisis_bruno` de `src/analisis.py` recorre todos los partidos de la matriz con un ciclo `for`. En cada fila suma los tiros del local y del visitante a un acumulador `tiros` y los goles totales a otro acumulador `goles`. Al final divide `tiros / goles` y arma la frase. Si se pide la gráfica, usa `plt.bar` para comparar tiros contra goles y la guarda en `salidas/graficas/`.

## Mi conclusión individual

En este proyecto aprendí cómo utilizar archivos CSV y analizar datos de una forma más ordenada. También aprendí a identificar los tipos de datos y a utilizar esa información para realizar cálculos y obtener resultados. Lo que más se me complicó fue la coordinación en equipo, porque algunas partes del programa no funcionaban correctamente cuando las juntábamos, así que tuvimos que revisar y cambiar varias cosas hasta lograr que funcionaran. En mi análisis me llamó la atención que en las dos temporadas hubo casi la misma cantidad de tiros, pero en 2023-2024 se anotaron 50 goles más. Esto significa que se necesitaron menos tiros para conseguir cada gol. Al final aprendí a usar mejor los archivos CSV, aunque creo que me falta seguir practicando.
