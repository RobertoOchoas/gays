# Aportación de Isabella Calderón Palencia ([MATRÍCULA])

**Qué hice en el proyecto.** [Isa: confirma o corrige] Me encargué del módulo `reportes.py` (reporte general, top N, filtros, reporte por categoría y exportar a archivo), de los objetivos del reporte y de mi análisis de victorias en casa.

## Análisis de Isa: equipos que más ganan en casa

**Pregunta:** ¿Qué equipos ganan más partidos jugando de local? ¿Se repiten de una temporada a otra?

**Columnas:** `resultado` y `local`. **Cruce:** cuento las victorias locales de cada equipo y las ordeno de mayor a menor. El usuario elige cuántos equipos ver (N).

**Resultados (N = 5):**

| Lugar | 2022-23 | Victorias | 2023-24 | Victorias |
|---|---|---:|---|---:|
| 1 | Barcelona | 15 | Atlético de Madrid | 16 |
| 2 | Real Madrid | 13 | Real Madrid | 16 |
| 3 | Atlético de Madrid | 13 | Girona | 15 |
| 4 | Villarreal | 12 | Barcelona | 15 |
| 5 | Osasuna | 11 | Athletic Bilbao | 12 |

Total de victorias locales en la liga: 182 en 2022-23 y 167 en 2023-24 (de 380 partidos).

Salida del programa (menú 6 → 4, probando N = 3 y N = 5):
```
[Isa] En 2022-2023 los 3 equipos con más victorias en casa fueron: Barcelona (15), Real Madrid (13), Ath Madrid (13).
[Isa] En 2022-2023 los 5 equipos con más victorias en casa fueron: Barcelona (15), Real Madrid (13), Ath Madrid (13), Villarreal (12), Osasuna (11).
[Isa] En 2023-2024 los 3 equipos con más victorias en casa fueron: Ath Madrid (16), Real Madrid (16), Girona (15).
[Isa] En 2023-2024 los 5 equipos con más victorias en casa fueron: Ath Madrid (16), Real Madrid (16), Girona (15), Barcelona (15), Ath Bilbao (12).
```

| 2022-23 | 2023-24 |
|---|---|
| ![](img/isa_grafica_2022.png) | ![](img/isa_grafica_2023.png) |

**Interpretación:** Real Madrid, Atlético de Madrid y Barcelona aparecen en el top 5 de las dos temporadas: son los equipos que más se hacen fuertes en casa. La gran sorpresa es Girona, que en 2023-24 entró al top 3 con 15 victorias de local. Al pasar de N = 3 a N = 5, el ranking de 2023-24 muestra que Barcelona quedó fuera del top 3 a pesar de tener las mismas victorias que Girona. En general, las victorias locales bajaron de 182 a 167, lo que coincide con que los visitantes mejoraron en 2023-24.

**Cómo lo hace el programa:** La función `analisis_isa` de `src/analisis.py` recorre los partidos con un `for` y, con un `if`, se queda solo con los que terminaron en "Victoria local". En un diccionario va contando las victorias de cada equipo. Después convierte el diccionario en una lista de tuplas `(victorias, equipo)` y la ordena de mayor a menor con un ordenamiento por selección hecho a mano (dos ciclos `for` anidados). Toma los primeros N con `pares[:n]` y grafica con `plt.bar`.

## Mi conclusión individual
[ESCRÍBELA TÚ]
