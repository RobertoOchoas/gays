
<div style="text-align:center;padding-top:110px;page-break-after:always">
<p style="font-size:15pt;color:#1f3b63;margin:0"><b>Tecnológico de Monterrey</b></p>
<p style="font-size:12pt;margin:6px 0 90px">Campus Guadalajara</p>
<p style="font-size:12pt;margin:0">Pensamiento algorítmico (TC1037) · Grupo 503</p>
<h1 style="font-size:26pt;color:#1f3b63;margin:30px 0 10px;border:0">Proyecto Integrador</h1>
<p style="font-size:16pt;margin:0 0 90px">Análisis de datos de La Liga española con Python<br><span style="font-size:12pt;color:#555">Temporadas 2022-2023 y 2023-2024</span></p>
<p style="font-size:12pt"><b>Profesora:</b> Tania del Carmen Rodríguez Flores</p>
<table style="margin:25px auto;font-size:11.5pt;border-collapse:collapse">
<tr><th style="padding:5px 18px;background:#e7edf5;border:1px solid #bbb">Integrante</th><th style="padding:5px 18px;background:#e7edf5;border:1px solid #bbb">Matrícula</th></tr>
<tr><td style="padding:4px 18px;border:1px solid #bbb">Roberto Ochoa Silva</td><td style="padding:4px 18px;border:1px solid #bbb">A01985980</td></tr>
<tr><td style="padding:4px 18px;border:1px solid #bbb">Bruno Preciado Aceves</td><td style="padding:4px 18px;border:1px solid #bbb">A01644431</td></tr>
<tr><td style="padding:4px 18px;border:1px solid #bbb">Evan Jáuregui Borbón</td><td style="padding:4px 18px;border:1px solid #bbb">A01789468</td></tr>
<tr><td style="padding:4px 18px;border:1px solid #bbb">Isabella Calderón Palencia</td><td style="padding:4px 18px;border:1px solid #bbb">A01648807</td></tr>
<tr><td style="padding:4px 18px;border:1px solid #bbb">Nicolás Melo Sifuentes</td><td style="padding:4px 18px;border:1px solid #bbb">A01985066</td></tr>
</table>
<p style="font-size:12pt;margin-top:60px">4 de diciembre de 2026</p>
</div>

## 1. Introducción
El fútbol genera una enorme cantidad de datos en cada partido: goles, tiros, resultados. Analizarlos permite responder preguntas que los aficionados se hacen siempre, por ejemplo si de verdad existe la ventaja de jugar en casa o si tirar más a portería garantiza más goles.

En este proyecto desarrollamos un programa en Python que lee archivos CSV con los 760 partidos de la primera división española (La Liga) de las temporadas 2022-2023 y 2023-2024, y permite al usuario explorarlos desde un menú con opciones de **estadísticas, reportes y gráficas**. El usuario elige qué columnas analizar y qué cálculo quiere ver. Además, cada integrante del equipo planteó una pregunta propia, cruzando dos columnas del dataset.

El reporte se organiza así: marco teórico, objetivos, desarrollo del programa, análisis de resultados por integrante, conclusiones individuales y del equipo, y el desglose del trabajo.

---

## 2. Marco teórico

### 2.1 Conceptos de programación
- **Algoritmo:** secuencia finita y ordenada de pasos para resolver un problema. Un **programa** es ese algoritmo escrito en un lenguaje que la computadora ejecuta, en nuestro caso Python.
- **Tipos de datos:** enteros (`int`, p. ej. goles), flotantes (`float`, p. ej. promedios), cadenas (`str`, p. ej. nombres de equipos) y booleanos (`bool`, resultado de comparaciones como `valor > limite`).
- **Operadores:** aritméticos (`+ - * / ** //  %`) para promedios, porcentajes y varianza; de comparación (`== < >`) y lógicos (`and`, `or`, `not`) dentro de los `if`.
- **Estructuras de decisión:** `if / elif / else` para elegir qué hacer según la opción del usuario o el valor de un dato.
- **Estructuras de repetición:** `while` mantiene los menús abiertos hasta que el usuario elige salir; `for` recorre las filas y columnas del archivo.
- **Funciones y programación modular:** cada tarea está en una función (`def` … `return`) y las funciones se agrupan en módulos (`datos.py`, `estadisticas.py`, etc.) que se importan desde `main.py`.
- **Datos estructurados:**
  - *Listas:* los valores de una columna, p. ej. todos los goles del local.
  - *Listas de listas (matrices):* la tabla completa del CSV, una lista por partido.
  - *Tuplas:* los encabezados del archivo, los pares `(valor, fila)` que se ordenan en los rankings y los rangos `(mínimo, máximo)`.
  - *Diccionarios:* para contar o agrupar por categoría, p. ej. victorias por equipo.

### 2.2 Investigación: librerías para leer archivos y graficar
**Archivos CSV.** Un CSV (*comma-separated values*) es un archivo de texto donde cada línea es un registro y los valores se separan con comas. La primera línea tiene los nombres de las columnas. Lo abren Excel, Google Sheets y casi cualquier lenguaje.

**Opciones que investigamos para leer el archivo:**
| Opción | Ventajas | Desventajas | ¿La usamos? |
|---|---|---|---|
| `open()` + `split(",")` | No necesita nada extra | Falla si un texto trae comas o comillas | No |
| Módulo `csv` (incluido en Python) | Maneja comillas, separadores y saltos de línea correctamente; no se instala | Regresa todo como texto; hay que convertir números | **Sí** |
| `pandas` | Muy potente para análisis | Hace los cálculos por ti (no practica algoritmos), hay que instalarla | No |

Usamos `csv.reader`, que regresa cada fila como lista de textos. Después convertimos cada valor a `int` o `float` cuando se puede (función `convertir_valor`) y detectamos qué columnas son numéricas (`detectar_tipos`). También detectamos si el archivo usa `,` o `;` como separador.

**Opciones que investigamos para graficar:**
| Opción | Ventajas | Desventajas | ¿La usamos? |
|---|---|---|---|
| `matplotlib` | Estándar en Python, muchos tipos de gráfica, guarda en PNG | Hay que instalarla (`pip install matplotlib`) | **Sí** |
| `seaborn` / `plotly` | Gráficas más vistosas o interactivas | Dependen de otras librerías, más complejas | No |

Con `matplotlib.pyplot` hacemos gráficas de **barras** (`plt.bar`), **línea** (`plt.plot`), **dispersión** (`plt.scatter`), **histograma** (`plt.hist`) y **pastel** (`plt.pie`). Cada gráfica lleva título y etiquetas de ejes (`plt.title`, `plt.xlabel`, `plt.ylabel`), se guarda con `plt.savefig` en `salidas/graficas/` y se muestra con `plt.show()`.

### 2.3 Estadística utilizada
- **Media:** suma de los valores entre la cantidad. **Mediana:** valor central de los datos ordenados. **Moda:** valor que más se repite.
- **Rango, varianza y desviación estándar:** qué tan dispersos están los datos respecto a la media.
- **Correlación de Pearson (r):** mide qué tan relacionadas están dos variables, de -1 a 1. Cerca de 0 significa poca relación.
- **Ordenamiento por selección y burbuja:** algoritmos para ordenar listas comparando elementos; los usamos para la mediana y los rankings.

### 2.4 Fuentes
- Football-Data.co.uk. (2024). *Spain football results and betting odds data: La Liga 2022/23 y 2023/24* [archivo CSV]. https://www.football-data.co.uk/spainm.php
- Python Software Foundation. (2025). *csv — CSV File Reading and Writing*. https://docs.python.org/3/library/csv.html
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95.
- Matplotlib Development Team. (2025). *Matplotlib documentation*. https://matplotlib.org/stable/
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C. (2009). *Introduction to Algorithms* (3.ª ed.). MIT Press.

---

## 3. Objetivos
**General:** Desarrollar un programa en Python que lea los resultados de La Liga desde archivos CSV y permita al usuario obtener estadísticas, reportes y gráficas configurables, aplicando los temas vistos en el curso.

**Específicos:**
1. Leer dos archivos CSV con el módulo `csv` y guardarlos como matrices, identificando columnas numéricas y de texto.
2. Calcular al menos diez medidas estadísticas con algoritmos propios, permitiendo al usuario elegir la columna y la medida.
3. Generar reportes ordenados, filtrados y agrupados por categoría, y exportarlos a un archivo.
4. Crear gráficas con `matplotlib` y guardarlas como imágenes.
5. Responder cinco preguntas sobre La Liga (una por integrante) cruzando dos columnas de datos, y escribir las conclusiones en un archivo de texto.

---

## 4. Desarrollo del programa

### 4.1 Estructura de archivos
| Archivo | Responsable | Qué hace |
|---|---|---|
| `main.py` | Roberto | Menú principal; carga el CSV y llama a cada submenú |
| `utils.py` | Roberto | Funciones de apoyo: títulos, validar entradas, imprimir tablas |
| `datos.py` | Bruno | Lee el CSV, detecta separador y tipos, filtra, agrupa y cuenta |
| `estadisticas.py` | Evan | Submenú de estadísticas |
| `reportes.py` | Isa | Submenú de reportes |
| `graficas.py` | Nico | Submenú de gráficas |
| `analisis.py` | Todos | Una pregunta por integrante y archivo de conclusiones |
| `data/laliga_2022_2023.csv`, `data/laliga_2023_2024.csv` | Bruno | Los datos (380 partidos cada uno) |

**Columnas del dataset:** `temporada`, `fecha`, `local`, `visitante` (texto); `goles_local`, `goles_visitante`, `goles_totales`, `tiros_local`, `tiros_visitante` (enteros); `resultado` (Victoria local / Empate / Victoria visitante).

Los datos viajan entre módulos siempre igual: `encabezados` (tupla), `matriz` (lista de listas) y `tipos` (lista con "num" o "texto").

### 4.2 Menú principal (`main.py`)
Al iniciar, el programa carga `data/laliga_2022_2023.csv` y muestra en el menú cuál es el CSV actual. Un ciclo `while True` muestra: 1 Estadísticas, 2 Reportes, 3 Gráficas, 4 Información del dataset, 5 Cargar otro CSV (por ejemplo `data/laliga_2023_2024.csv`), 6 Análisis del equipo y 0 Salir. Con `if/elif` se decide a qué submenú ir. Todas las entradas pasan por `pedir_opcion`, que usa `try/except` y un `while` para que el programa no truene si el usuario escribe letras o un número fuera de rango. Si la ruta del CSV no existe, el programa avisa y sigue funcionando.

Salida real del menú principal:

```
==================================================
MENÚ PRINCIPAL
==================================================
CSV actual: laliga_2022_2023.csv
1 - Estadísticas
2 - Reportes
3 - Gráficas
4 - Ver información del dataset
5 - Cargar otro archivo CSV
6 - Análisis del equipo (La Liga) y conclusiones .txt
0 - Salir
Elige una opción:
```

### 4.3 Lectura del archivo (`datos.py`)
`cargar_csv` lee la primera línea para saber si el separador es `,` o `;`, usa `csv.reader` para leer las filas, ignora las vacías o incompletas y convierte cada celda con `convertir_valor` (intenta `int`, luego `float`, si no la deja como texto). `detectar_tipos` marca cada columna como numérica si todos sus valores son números. Otras funciones: `obtener_columna`, `filtrar_filas`, `valores_unicos`, `contar_valores` y `agrupar`.

### 4.4 Estadísticas (`estadisticas.py`)
Diez funciones hechas a mano: suma, conteo, media, mediana, moda, mínimo, máximo, rango (tupla), varianza y desviación estándar, más la correlación. La mediana usa un ordenamiento por selección propio. Submenú: elegir columna y estadística (**aquí el usuario configura qué estadística ver**), resumen completo, estadística por categoría y comparar dos columnas.

### 4.5 Reportes (`reportes.py`)
Reporte general, top N mayores o menores (tuplas `(valor, fila)` ordenadas con burbuja), filtros por texto o número, reporte por categoría (matriz `[categoría, cantidad, suma, promedio]`) y exportar el último reporte a un CSV en `salidas/` (**escritura de archivos**).

### 4.6 Gráficas (`graficas.py`)
Barras, línea, dispersión, histograma y pastel, con columnas elegidas por el usuario. Todas se guardan como PNG en `salidas/graficas/`; si ya existe una gráfica con el mismo nombre, se guarda como copia (`_2`, `_3`) para no borrar la anterior.

### 4.7 Análisis del equipo (`analisis.py`)
Carga las dos temporadas y tiene una función por integrante que cruza dos columnas (ver sección 5). La opción 6 escribe `salidas/conclusiones.txt` con 9 conclusiones calculadas (puntos extra, opción 1). Cada función revisa los casos que podrían dividir entre cero.

Submenú de análisis:

```
ANÁLISIS DEL EQUIPO (LA LIGA)
==================================================
1 - Roberto: ¿se meten más goles de local o de visitante?
2 - Bruno: ¿cuántos tiros se necesitan por gol?
3 - Evan: ¿qué temporada tuvo más goles?
4 - Isa: ¿qué equipos ganan más en casa? (top N)
5 - Nico: ¿más tiros significa más goles?
6 - Guardar todas las conclusiones en un archivo .txt
0 - Volver
```

Contenido del archivo generado:

```
CONCLUSIONES DEL ANÁLISIS DE LA LIGA (2022-2023 y 2023-2024)

1. [Roberto] En 2022-2023 los locales anotaron 1.46 goles por partido y los visitantes 1.06: el local mete 37.6% más goles.
2. [Bruno] En 2022-2023 hubo 9357 tiros y 955 goles: se necesitaron 9.8 tiros por cada gol.
3. [Isa] En 2022-2023 los 3 equipos con más victorias en casa fueron: Barcelona (15), Real Madrid (13), Ath Madrid (13).
4. [Nico] En 2022-2023 la correlación entre tiros y goles del local es 0.27 (relación débil).
5. [Roberto] En 2023-2024 los locales anotaron 1.48 goles por partido y los visitantes 1.16: el local mete 27.9% más goles.
6. [Bruno] En 2023-2024 hubo 9296 tiros y 1005 goles: se necesitaron 9.25 tiros por cada gol.
7. [Isa] En 2023-2024 los 3 equipos con más victorias en casa fueron: Ath Madrid (16), Real Madrid (16), Girona (15).
8. [Nico] En 2023-2024 la correlación entre tiros y goles del local es 0.19 (relación débil).
9. [Evan] El promedio de goles por partido subió de 2.51 (2022-2023) a 2.64 (2023-2024).
```

### 4.8 Temas del curso utilizados
| Tema | Dónde |
|---|---|
| Tipos de datos (int, float, str, bool) | Goles (int), promedios (float), equipos (str), comparaciones (bool) |
| Operadores matemáticos | Promedios, porcentajes, varianza, correlación |
| Funciones y programación modular | 7 módulos con funciones `def`/`return` |
| Uso de librerías | `csv`, `matplotlib`, `math`, `os` |
| if con operadores lógicos | Validaciones y filtros (`and`, `or`) |
| while y for | Menús (`while`), recorridos de filas (`for`) |
| Listas, matrices, tuplas | Columnas, tabla completa y resumen por categoría, encabezados y rankings |
| Lectura y escritura de archivos | `cargar_csv`, exportar reporte, `conclusiones.txt` |

### 4.9 Pruebas realizadas
| Entrada | Resultado esperado | Resultado obtenido |
|---|---|---|
| Letras en un menú (`abc`) | Volver a pedir un número | Correcto |
| Número fuera de rango (9) | Volver a pedir un número | Correcto |
| CSV inexistente (`noexiste.csv`) | Avisar sin cerrar el programa | Correcto |
| Cargar `data/laliga_2023_2024.csv` desde Thonny o terminal | Cargar el archivo | Correcto |
| Media de `goles_local` 2022-23 | 1.46 (comprobado con Excel) | 1.46 |
| Top 5 victorias en casa 2023-24 | Atlético y Real Madrid con 16 | Correcto |
| Misma gráfica dos veces | No sobrescribir la primera | Se guarda `_2` |
| Opción 6 → 6 | Archivo `conclusiones.txt` con 9 datos | Correcto |

---

## 5. Análisis de resultados

### Análisis de Roberto: goles de local vs. visitante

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

### Análisis de Bruno: tiros necesarios por gol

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

### Análisis de Evan: goles por temporada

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

### Análisis de Isa: equipos que más ganan en casa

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

### Análisis de Nico: relación entre tiros y goles

#### Pregunta

¿Qué relación hay entre la cantidad de tiros del equipo local y los goles que anota en un partido? ¿Cómo cambia esa relación entre 2022–23 y 2023–24?

#### Columnas y método

Crucé `tiros_local` y `goles_local`. Cada fila aporta un par de valores del mismo partido. El menú permite elegir la temporada y calcula el coeficiente de correlación de Pearson, que mide la dirección y la fuerza de la relación lineal. Analicé 380 partidos por temporada.

#### Resultados

| Temporada | Partidos | Tiros locales por partido | Goles locales por partido | Pearson (r) |
|---|---:|---:|---:|---:|
| 2022–23 | 380 | 13.94 | 1.46 | 0.2703 |
| 2023–24 | 380 | 13.86 | 1.48 | 0.1867 |

Comprobé los coeficientes a partir de los dos CSV de La Liga. En la consola se muestran redondeados a **0.27** y **0.19**.

Encontré una asociación lineal positiva y débil en ambas temporadas. El coeficiente bajó aproximadamente 0.08 en 2023–24, lo que indica una asociación lineal más débil en los partidos observados. El conteo de tiros por sí solo explica poco de la variación en goles y el análisis no permite atribuir el cambio a una causa.

#### Cómo funciona el programa

La función `analisis_nico` de [src/analisis.py](https://github.com/RobertoOchoas/gays/blob/main/src/analisis.py) recibe la temporada elegida como una tupla con el nombre, los encabezados y la matriz de partidos. Busca las dos columnas, extrae sus valores en listas y calcula sus promedios. Un ciclo `for` recorre los pares y acumula los productos de sus desviaciones respecto a los promedios y las desviaciones al cuadrado. De esas sumas obtiene Pearson. Con `if` y `elif` clasifica la fuerza de la relación y, si se pidió graficar, usa Matplotlib para guardar una dispersión.

| 2022-23 | 2023-24 |
|---|---|
| ![](img/nico_grafica_2022.png) | ![](img/nico_grafica_2023.png) |

---

## 6. Conclusiones individuales

**Roberto:** En este proyecto apliqué lo que aprendimos de funciones y, con ayuda de IA, investigué cómo leer archivos CSV en Python; así conocí la librería csv, que es la que usamos para leer los datos. Con las librerías csv, matplotlib, math y os creamos el programa, y con las funciones aplicamos la programación modular, para que cada función haga una tarea específica. Usamos ciclos while y for para que las estadísticas se calcularan con puro código y de forma automática, sin hacerlas a mano. Lo que más se me complicó fue juntar lo que ya sabía hacer con lo nuevo: fusionar todas las operaciones que ya dominaba con sacar los datos de un archivo CSV para que funcionaran juntas. Mi parte fue calcular el promedio de goles del equipo local contra el visitante y la diferencia en porcentaje, y con eso comprobé que sí existe la ventaja de jugar en casa. Me llevo todo esto para futuros proyectos de programación y para los retos que se me presenten en mi carrera.

**Bruno:** En este proyecto aprendí cómo utilizar archivos CSV y analizar datos de una forma más ordenada. También aprendí a identificar los tipos de datos y a utilizar esa información para realizar cálculos y obtener resultados. Lo que más se me complicó fue la coordinación en equipo, porque algunas partes del programa no funcionaban correctamente cuando las juntábamos, así que tuvimos que revisar y cambiar varias cosas hasta lograr que funcionaran. En mi análisis me llamó la atención que en las dos temporadas hubo casi la misma cantidad de tiros, pero en 2023-2024 se anotaron 50 goles más. Esto significa que se necesitaron menos tiros para conseguir cada gol. Al final aprendí a usar mejor los archivos CSV, aunque creo que me falta seguir practicando.

**Evan:** En este proyecto aprendí a programar paso a paso cálculos como el promedio y la mediana, usando ciclos y sumas en lugar de solo pedir el resultado ya hecho. Lo que más se me complicó fue la mediana, porque hay que ordenar los datos antes y cambia según si la cantidad es par o impar. Se resuelve ordenando la lista por selección y tomando el valor central, o promediando los dos centrales si es par, y probando con listas pequeñas. En mi análisis me llamó la atención que el promedio de goles por partido pasó de 2.51 en 2022-2023 a 2.64 en 2023-2024. Parece poco, pero equivale a unos 50 goles más en la temporada. Me llevo la importancia de comprobar los resultados con otro método, como Excel o una calculadora, algo que me puede servir al analizar datos de laboratorio.

**Isa:** En este proyecto aprendí a usar un diccionario para contar las victorias de cada equipo y a ordenar una lista con mi propio código, en lugar de dejar que Excel lo hiciera por mí. Lo que más se me complicó fue usar Git y GitHub porque al principio no entendía bien cómo subir mis cambios ni cómo bajar los de mis compañeros, pero lo resolví practicando los pasos varias veces y preguntándole al equipo cuando me trababa. En mi análisis me llamó la atención lo parejo que está el top 5: en 2023-2024 Atlético y Real Madrid empataron con 16 victorias en casa, y Girona y Barcelona quedaron justo atrás con 15, así que un solo partido podía cambiar el orden. Me llevo que trabajar con datos reales y con un equipo exige organizarse tanto como saber programar.

**Nico:** En este análisis trabajé con la correlación de Pearson para comparar los tiros y los goles del equipo local. Lo que tuve que aclarar fue cómo interpretar un resultado positivo pero débil. Comparé los coeficientes de las dos temporadas y vi que la relación era débil en ambas, aunque disminuyó en la segunda. Al revisar el cálculo entendí por qué cada número de tiros debe emparejarse con los goles del mismo partido. También entendí que esta medida describe una tendencia general y que el número de tiros por sí solo explica poco de cuántos goles se anotan.

## 7. Conclusión del equipo
Logramos construir un programa que convierte dos archivos con 760 partidos en información útil, haciendo nosotros mismos los cálculos en lugar de dejárselos a una librería. Eso nos obligó a entender cómo funciona por dentro un promedio, un ordenamiento o una correlación. Con los datos confirmamos la ventaja de jugar en casa, vimos que los goles aumentaron de una temporada a otra y que tirar más no garantiza anotar. Dividir el programa en módulos con un formato de datos común nos permitió trabajar en paralelo. Como mejora, nos gustaría agregar más temporadas y datos como los tiros a puerta, para explicar por qué cambió la eficiencia de un año a otro, y que el ranking avise cuando hay un empate en el último lugar mostrado.

**Puntos extra:** realizamos la opción 1 (archivo `conclusiones.txt` con 9 conclusiones) y la opción 2 (más de 3 gráficas guardadas en archivo). Por acuerdo de todo el equipo, las dos opciones son acumulables y ambas se aplican al examen de medio término: 10 puntos por la opción 1 y 10 puntos por la opción 2, en total 20 puntos.

## 8. Desglose del trabajo por integrante
| Integrante | Trabajo realizado |
|---|---|
| Roberto | Coordiné al equipo y organicé el repositorio en GitHub con la división del trabajo y las instrucciones de cada integrante. Me encargué del menú principal (`main.py`) y de las funciones de apoyo (`utils.py`), de integrar las partes de todos, de mi análisis de goles de local contra visitante y de preparar la entrega. Usé IA (Claude) como apoyo para organizar el proyecto y generar parte del código, que después revisé y probé. |
| Bruno | Me encargué del módulo `datos.py` (lectura del CSV, detección de separador y tipos de columna, filtros y agrupación), de la descripción del dataset de La Liga y del marco teórico, y de mi análisis de tiros por gol. |
| Evan | Me encargué del módulo `estadisticas.py` (las 10 medidas estadísticas calculadas a mano, el ordenamiento por selección y la correlación) y de mi análisis de goles por temporada. |
| Isa | Me encargué del módulo `reportes.py` (reporte general, top N, filtros, reporte por categoría y exportar a archivo), de los objetivos del reporte y de mi análisis de victorias en casa. |
| Nico | Revisé los requisitos de Canvas y trabajé el análisis de tiros y goles del local. Para mi sección, comparé las dos temporadas y revisé cómo se obtienen los valores de Pearson. También me toca reunir las secciones del equipo y dar formato al PDF final. |

### Apoyo de IA
Como permitió la profesora, usamos IA (Claude y ChatGPT) como apoyo para entender temas que no habíamos visto en clase, en especial la lectura de archivos CSV y las gráficas con Matplotlib, y para revisar el código y la redacción. Cada integrante revisó, probó y puede explicar su parte del programa y de su análisis.
