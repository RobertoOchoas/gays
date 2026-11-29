# BORRADOR DEL REPORTE: Proyecto Integrador (La Liga)

> Lo que está entre **[corchetes]** lo llena cada quien (ver `PENDIENTES.md`). Todo lo demás ya está escrito: revísenlo y corrijan lo que no les guste.

---

## Portada
- Tecnológico de Monterrey
- Pensamiento algorítmico (TC1037), grupo 503
- **Proyecto Integrador: Análisis de datos de La Liga española con Python**
- Profesores: Diego David Avalos De la Torre y Tania del Carmen Rodríguez Flores
- Equipo:
  - Roberto Ochoa Silva, A01985980
  - Bruno [apellidos], [matrícula]
  - Evan Jáuregui Borbón, [matrícula]
  - Isabella Calderón Palencia, [matrícula]
  - Nicolás Melo Sifuentes, A01985066
- Fecha: 4 de diciembre de 2026

---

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
Un ciclo `while True` muestra: 1 Estadísticas, 2 Reportes, 3 Gráficas, 4 Información del dataset, 5 Cargar otro CSV, 6 Análisis del equipo, 0 Salir. Con `if/elif` se decide a qué submenú ir. Todas las entradas pasan por `pedir_opcion`, que usa `try/except` y un `while` para que el programa no truene si el usuario escribe letras o un número fuera de rango.
[Captura del menú principal]

### 4.3 Lectura del archivo (`datos.py`)
`cargar_csv` lee la primera línea para saber si el separador es `,` o `;`, usa `csv.reader` para leer las filas, ignora las vacías o incompletas y convierte cada celda con `convertir_valor` (intenta `int`, luego `float`, si no la deja como texto). `detectar_tipos` marca cada columna como numérica si todos sus valores son números. Otras funciones: `obtener_columna`, `filtrar_filas`, `valores_unicos`, `contar_valores` y `agrupar`.

### 4.4 Estadísticas (`estadisticas.py`)
Diez funciones hechas a mano: suma, conteo, media, mediana, moda, mínimo, máximo, rango (tupla), varianza y desviación estándar, más la correlación. La mediana usa un ordenamiento por selección propio. Submenú: elegir columna y estadística (**aquí el usuario configura qué estadística ver**), resumen completo, estadística por categoría y comparar dos columnas.
[Captura]

### 4.5 Reportes (`reportes.py`)
Reporte general, top N mayores o menores (tuplas `(valor, fila)` ordenadas con burbuja), filtros por texto o número, reporte por categoría (matriz `[categoría, cantidad, suma, promedio]`) y exportar el último reporte a un CSV en `salidas/` (**escritura de archivos**).
[Captura]

### 4.6 Gráficas (`graficas.py`)
Barras, línea, dispersión, histograma y pastel, con columnas elegidas por el usuario. Todas se guardan en `salidas/graficas/`.
[Captura de 2 o 3 gráficas]

### 4.7 Análisis del equipo (`analisis.py`)
Carga las dos temporadas y tiene una función por integrante que cruza dos columnas (ver sección 5). La opción 6 escribe `salidas/conclusiones.txt` con 9 conclusiones calculadas.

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

---

## 5. Análisis de resultados
> Cada integrante pega aquí su sección siguiendo `reporte/GUIA_ANALISIS.md`.

### 5.1 Roberto: goles de local vs. visitante
[Sección de Roberto]

### 5.2 Bruno: tiros necesarios por gol
[Sección de Bruno]

### 5.3 Evan: goles por temporada
[Sección de Evan]

### 5.4 Isa: equipos que más ganan en casa
[Sección de Isa]

### 5.5 Nico: relación entre tiros y goles
[Sección de Nico]

---

## 6. Conclusiones individuales
**Roberto:** [la escribe Roberto]

**Bruno:** [la escribe Bruno]

**Evan:** [la escribe Evan]

**Isa:** [la escribe Isa]

**Nico:** [la escribe Nico]

## 7. Conclusión del equipo
[Borrador para ajustar entre todos] Logramos construir un programa que convierte dos archivos con 760 partidos en información útil, haciendo nosotros mismos los cálculos en lugar de dejárselos a una librería. Eso nos obligó a entender cómo funciona por dentro un promedio, un ordenamiento o una correlación. Con los datos confirmamos la ventaja de jugar en casa, vimos que los goles aumentaron de una temporada a otra y que tirar más no garantiza anotar. Dividir el programa en módulos con un formato de datos común nos permitió trabajar en paralelo. [Agregar qué mejorarían.]

**Puntos extra:** realizamos la opción 1 (archivo `conclusiones.txt` con 9 conclusiones) y la opción 2 (más de 3 gráficas guardadas en archivo). Por acuerdo de todo el equipo, los puntos se aplican a: [quiz/actividad más baja **o** examen de medio término].

## 8. Desglose del trabajo por integrante
| Integrante | Programa | Reporte |
|---|---|---|
| Roberto | [lo que hizo realmente] | [ ] |
| Bruno | [ ] | [ ] |
| Evan | [ ] | [ ] |
| Isa | [ ] | [ ] |
| Nico | [ ] | [ ] |

[Si usaron IA y el profe lo permite, mencionarlo aquí o en un apéndice.]
