# BORRADOR del reporte (revisar y ajustar antes de entregar)

> Lo que está entre [corchetes] hay que llenarlo. Cuando elijan el dataset real, cambien los ejemplos de ventas de ropa por lo que corresponda. Las **conclusiones individuales las escribe cada quien**. Revisen la política de uso de IA de la materia.

---

## Portada
- Tecnológico de Monterrey
- Pensamiento algorítmico (TC1037), grupo [ ]
- Proyecto Integrador: Análisis de datos con Python
- Profesor(a): [ ]
- Equipo: Roberto Ochoa Silva (A01985980), Bruno [ ] ([matrícula]), Evan [ ] ([ ]), Isa [ ] ([ ]), Nico [ ] ([ ])
- Fecha: 4 de diciembre de 2026

---

## 1. Introducción
Hoy casi cualquier actividad genera datos, y saber leerlos ayuda a tomar mejores decisiones. En este proyecto desarrollamos un programa en Python que lee un archivo CSV con [descripción del dataset: p. ej. registros de ventas de ropa de una tienda en línea] y permite al usuario explorarlo desde un menú con tres opciones: estadísticas, reportes y gráficas.

El usuario decide qué columna analizar y qué cálculo quiere ver; el programa hace los cálculos con algoritmos propios (sumas, promedios, ordenamientos y búsquedas escritos con ciclos) y usa la librería matplotlib para generar gráficas.

El reporte se organiza así: primero presentamos el marco teórico y los objetivos; después explicamos cómo está construido el programa; luego analizamos los resultados obtenidos con el dataset; y al final cerramos con las conclusiones individuales y del equipo, y el desglose del trabajo.

---

## 2. Marco teórico
**Algoritmo y programa.** Un algoritmo es una secuencia finita y ordenada de pasos para resolver un problema; un programa es la implementación de ese algoritmo en un lenguaje que la computadora puede ejecutar, en nuestro caso Python.

**Archivos CSV.** Un CSV (*comma-separated values*) es un archivo de texto donde cada línea es un registro y los valores se separan con comas (a veces con punto y coma). La primera línea suele contener los nombres de las columnas. Es un formato muy usado para compartir datos porque lo abren Excel, Google Sheets y casi cualquier lenguaje.

**Estructuras de datos usadas.**
- *Lista*: colección ordenada y modificable (`[1, 2, 3]`). La usamos para guardar los valores de una columna.
- *Matriz*: lista de listas; cada lista interna es una fila. Así guardamos toda la tabla del CSV.
- *Tupla*: colección ordenada que no se puede modificar (`("id", "fecha")`). La usamos para los encabezados, para los pares `(valor, fila)` al ordenar y para rangos `(mínimo, máximo)`.
- *Diccionario*: pares clave–valor; lo usamos para agrupar y contar por categoría.

**Estructuras de control.** `if/elif/else` permite tomar decisiones; `while` repite mientras se cumpla una condición (lo usamos en los menús) y `for` recorre listas y rangos (lo usamos para recorrer filas y columnas).

**Funciones.** Bloques de código con nombre que reciben parámetros y regresan un resultado (`def` y `return`). Permiten dividir el programa en partes pequeñas, reutilizables y fáciles de probar.

**Estadística descriptiva.** Resume un conjunto de datos con medidas de tendencia central (media, mediana, moda) y de dispersión (rango, varianza, desviación estándar). La correlación de Pearson mide qué tan relacionadas linealmente están dos variables, con valores entre -1 y 1.

**Algoritmos de ordenamiento.** Usamos *selección* (busca el menor y lo pone al inicio, repitiendo con el resto) y *burbuja* (compara pares vecinos y los intercambia si están en desorden). Ambos tienen complejidad O(n²), suficiente para los tamaños de datos de este proyecto.

**Librerías.** `csv` (incluida en Python) lee el archivo; `matplotlib` genera gráficas de barras, línea, dispersión, histograma y pastel; `math` aporta la raíz cuadrada; `os` maneja carpetas y rutas.

**Fuentes** (dar formato APA u otro que pida la materia):
- Python Software Foundation. (2025). *csv — CSV File Reading and Writing*. https://docs.python.org/3/library/csv.html
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3.ª ed.). MIT Press.
- [Fuente del dataset]

---

## 3. Objetivos
**General:** Desarrollar un programa en Python que lea un archivo CSV y permita al usuario obtener estadísticas, reportes y gráficas configurables de sus datos, aplicando estructuras de control, funciones y estructuras de datos vistas en el curso.

**Específicos:**
1. Leer y limpiar un archivo CSV, guardándolo como una matriz e identificando columnas numéricas y de texto.
2. Calcular al menos diez medidas estadísticas con algoritmos propios, permitiendo al usuario elegir la columna y la medida.
3. Generar reportes ordenados, filtrados y agrupados por categoría, con la opción de exportarlos a un archivo.
4. Crear cinco tipos de gráficas con matplotlib a partir de columnas elegidas por el usuario.
5. Interpretar los resultados obtenidos para sacar conclusiones sobre [el tema del dataset].

---

## 4. Desarrollo del programa

### 4.1 Estructura
| Archivo | Responsable | Qué hace |
|---|---|---|
| `main.py` | Roberto | Menú principal; carga el CSV y llama a cada submenú |
| `utils.py` | Roberto | Funciones de apoyo: títulos, validar entradas, imprimir tablas |
| `datos.py` | Bruno | Lee el CSV, detecta separador y tipos, filtra, agrupa y cuenta |
| `estadisticas.py` | Evan | Submenú de estadísticas |
| `reportes.py` | Isa | Submenú de reportes |
| `graficas.py` | Nico | Submenú de gráficas |

Los datos viajan entre módulos siempre en el mismo formato: `encabezados` (tupla), `matriz` (lista de listas) y `tipos` (lista con "num" o "texto").

[Insertar diagrama de flujo del menú principal]

### 4.2 Menú principal (`main.py`)
Al iniciar se carga `data/[archivo].csv`. Un ciclo `while True` muestra las opciones 1-Estadísticas, 2-Reportes, 3-Gráficas, 4-Información del dataset, 5-Cargar otro CSV y 0-Salir. Con `if/elif` se decide a qué submenú ir. Todas las entradas se validan con `pedir_opcion`, que usa `try/except` para que el programa no truene si el usuario escribe letras o un número fuera de rango.

### 4.3 Lectura de datos (`datos.py`)
`cargar_csv` lee la primera línea para saber si el separador es coma o punto y coma, ignora filas vacías o incompletas y convierte cada celda a `int`, `float` o texto con `convertir_valor`. `detectar_tipos` revisa cada columna y la marca como numérica si todos sus valores (no vacíos) son números. Otras funciones: `obtener_columna`, `filtrar_filas`, `valores_unicos`, `contar_valores` y `agrupar` (diccionario categoría → lista de números).

### 4.4 Estadísticas (`estadisticas.py`)
Diez funciones calculadas a mano: suma, conteo, media, mediana, moda, mínimo, máximo, rango (tupla), varianza y desviación estándar. La mediana usa un ordenamiento por selección propio. Submenú:
1. **Elegir columna y estadística** (aquí el usuario configura lo que quiere ver).
2. Resumen completo de una columna.
3. Estadística (media, suma o conteo) por categoría.
4. Comparar dos columnas con su correlación de Pearson.

### 4.5 Reportes (`reportes.py`)
1. Reporte general: filas, columnas, tipo y rango `(mín, máx)` de cada columna.
2. Top N mayores o menores: arma tuplas `(valor, fila)` y las ordena con burbuja.
3. Filtrar por categoría o por número mayor/menor que un límite.
4. Reporte por categoría: matriz resumen `[categoría, cantidad, suma, promedio]`.
5. Exportar el último reporte a un CSV en la carpeta `salidas/`.

### 4.6 Gráficas (`graficas.py`)
Barras (suma, promedio o conteo por categoría), línea, dispersión, histograma (el usuario elige los intervalos) y pastel (máximo 8 categorías, el resto en "Otros"). Todas tienen título y ejes, se guardan como PNG en `salidas/graficas/` y se muestran en pantalla.

### 4.7 Cumplimiento de requisitos
| Requisito | Dónde |
|---|---|
| Menú con 3 opciones y submenús | `main.py` y los tres submenús |
| CSV | `datos.cargar_csv` |
| Usuario configura la estadística | Estadísticas → opción 1 |
| if, while, for | Todos los módulos |
| Funciones | Todo el programa está dividido en funciones |
| Listas, matrices, tuplas | Columnas (listas), tabla y resumen por categoría (matrices), encabezados, rangos y pares de ordenamiento (tuplas) |
| Librería para leer y graficar | `csv` y `matplotlib` |

[Agregar capturas del programa funcionando]

---

## 5. Análisis de resultados
> Esta sección se escribe **con el dataset real**. Corran cada opción, tomen captura y expliquen qué significa.

### 5.1 Estadísticas (Evan)
[Resumen completo de las columnas principales. ¿Cuál tiene más variación (desviación estándar)? ¿La media y la mediana se parecen o hay valores extremos? ¿Qué categoría tiene el promedio más alto? ¿Hay correlación entre alguna pareja de columnas?]

### 5.2 Reportes (Isa)
[Top 5 registros más altos y más bajos y qué tienen en común. Reporte por categoría: ¿qué categoría concentra más registros o más total? Algún filtro interesante.]

### 5.3 Gráficas (Nico)
[Insertar las 5 gráficas e interpretar cada una: qué categoría domina, cómo se distribuyen los valores, si hay tendencia o puntos atípicos.]

---

## 6. Conclusiones individuales
**Roberto:** [la escribe Roberto]
**Bruno:** [la escribe Bruno]
**Evan:** [la escribe Evan]
**Isa:** [la escribe Isa]
**Nico:** [la escribe Nico]

## 7. Conclusión del equipo
[Borrador para ajustar entre todos:] Logramos construir un programa que convierte un archivo de datos en información útil sin depender de librerías de análisis, lo que nos obligó a entender cómo funcionan por dentro un promedio, un ordenamiento o un filtro. Dividir el programa en módulos con un formato de datos común nos permitió trabajar en paralelo y luego unir todo sin conflictos. [Agregar lo que aprendieron del dataset y qué mejorarían.]

## 8. Desglose del trabajo por integrante
| Integrante | Programa | Reporte |
|---|---|---|
| Roberto | `main.py`, `utils.py`, integración, entrega | Portada, introducción, desarrollo del programa, desglose |
| Bruno | `datos.py`, selección del dataset | Marco teórico, descripción del dataset |
| Evan | `estadisticas.py` | Análisis de estadísticas |
| Isa | `reportes.py` | Objetivos, análisis de reportes, conclusión del equipo |
| Nico | `graficas.py` | Análisis de gráficas, formato y armado del PDF |
