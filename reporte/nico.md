# Mi aportación al proyecto · Nicolás Melo Sifuentes

**Matrícula:** A01985066

**Qué hice en el proyecto.** Revisé los requisitos de Canvas y trabajé el análisis de tiros y goles del local. Para mi sección, comparé las dos temporadas y revisé cómo se obtienen los valores de Pearson. También me toca reunir las secciones del equipo y dar formato al PDF final.

**Voto para los puntos extra.** Mi voto es aplicar ambos bonos al examen de medio término.

## Pregunta

¿Qué relación hay entre la cantidad de tiros del equipo local y los goles que anota en un partido? ¿Cómo cambia esa relación entre 2022–23 y 2023–24?

## Columnas y método

Crucé `tiros_local` y `goles_local`. Cada fila aporta un par de valores del mismo partido. El menú permite elegir la temporada y calcula el coeficiente de correlación de Pearson, que mide la dirección y la fuerza de la relación lineal. Analicé 380 partidos por temporada.

## Resultados

| Temporada | Partidos | Tiros locales por partido | Goles locales por partido | Pearson (r) |
|---|---:|---:|---:|---:|
| 2022–23 | 380 | 13.94 | 1.46 | 0.2703 |
| 2023–24 | 380 | 13.86 | 1.48 | 0.1867 |

Comprobé los coeficientes a partir de los dos CSV de La Liga. En la consola se muestran redondeados a **0.27** y **0.19**.

Encontré una asociación lineal positiva y débil en ambas temporadas. El coeficiente bajó aproximadamente 0.08 en 2023–24, lo que indica una asociación lineal más débil en los partidos observados. El conteo de tiros por sí solo explica poco de la variación en goles y el análisis no permite atribuir el cambio a una causa.

## Cómo funciona el programa

La función `analisis_nico` de [src/analisis.py](https://github.com/RobertoOchoas/gays/blob/main/src/analisis.py) recibe la temporada elegida como una tupla con el nombre, los encabezados y la matriz de partidos. Busca las dos columnas, extrae sus valores en listas y calcula sus promedios. Un ciclo `for` recorre los pares y acumula los productos de sus desviaciones respecto a los promedios y las desviaciones al cuadrado. De esas sumas obtiene Pearson. Con `if` y `elif` clasifica la fuerza de la relación y, si se pidió graficar, usa Matplotlib para guardar una dispersión.

## Gráficas y pruebas para el PDF

Ejecutar `python src/main.py` desde la versión actual de `main`. Elegir **6 → 5** y correr ambas temporadas. En cada dispersión, X representa los tiros y Y los goles del equipo local. Cada punto corresponde a un partido. Los puntos con el mismo par de valores pueden quedar superpuestos.

| Temporada elegida | Salida en consola | PNG generado en `salidas/graficas/` |
|---|---|---|
| 2022–2023 | `correlación 0.27`, relación débil | `nico_tiros_vs_goles_2022-2023.png` |
| 2023–2024 | `correlación 0.19`, relación débil | `nico_tiros_vs_goles_2023-2024.png` |

Probé mi función con ambas temporadas. Estos fueron los resultados de la consola:

```text
[Nico] En 2022-2023 la correlación entre tiros y goles del local es 0.27 (relación débil): tirar más ayuda, pero no garantiza goles.
[Nico] En 2023-2024 la correlación entre tiros y goles del local es 0.19 (relación débil): tirar más ayuda, pero no garantiza goles.
```

![Tiros y goles del local en 2022–23](img/nico_tiros_vs_goles_2022-2023.png)

![Tiros y goles del local en 2023–24](img/nico_tiros_vs_goles_2023-2024.png)

Interpreto estos resultados como una asociación entre tiros y goles.

## Mi conclusión individual

En este análisis trabajé con la correlación de Pearson para comparar los tiros y los goles del equipo local. Lo que tuve que aclarar fue cómo interpretar un resultado positivo pero débil. Comparé los coeficientes de las dos temporadas y vi que la relación era débil en ambas, aunque disminuyó en la segunda. Al revisar el cálculo entendí por qué cada número de tiros debe emparejarse con los goles del mismo partido. También entendí que esta medida describe una tendencia general y que el número de tiros por sí solo explica poco de cuántos goles se anotan.

[Guía de análisis del equipo](https://github.com/RobertoOchoas/gays/blob/main/reporte/GUIA_ANALISIS.md)

![Consola de Thonny con ambas temporadas](img/thonny_consola.png)
