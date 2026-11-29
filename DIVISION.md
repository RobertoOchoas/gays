# División del trabajo

> **Actualización:** el programa ya está completo y funcionando en `main`, y hay un borrador del reporte en `reporte/BORRADOR.md`. Ahora la tarea de cada quien es: **entender y poder explicar su módulo** (léelo con tu IA, pruébalo, mejóralo si quieres), adaptarlo al dataset real y **escribir/ajustar su parte del reporte** con resultados reales. Las conclusiones individuales las escribe cada quien.

## Qué pide el proyecto (resumen)
- **Programa (15%)**: Python, menú con mínimo 3 opciones: **estadísticas, reportes y gráficas**, cada una con su submenú. Usa 1 o 2 CSV. El usuario configura qué estadística quiere ver. Debe usar `if`, `while/for`, funciones, listas, matrices y tuplas, y una librería para leer archivos y graficar.
- **Reporte PDF (85%)**: portada, introducción, marco teórico, objetivos, desarrollo del programa, análisis de resultados, conclusión individual (una por persona), conclusión del equipo y desglose del trabajo por integrante.
- Entrega: programa con todos sus archivos (zip si son más de 4) + reporte PDF.

## Reparto

| Persona | Código (15%) | Reporte (85%) |
|---|---|---|
| **Roberto** | `main.py`, `utils.py`, menú principal, integración, merges a `main`, zip final | Portada, Introducción, Desglose del trabajo por integrante, compilar "Desarrollo del programa" |
| **Bruno** | `datos.py`: carga/limpieza del CSV, tipos, filtros; **elegir y describir el dataset** | Marco teórico, descripción del dataset (diccionario de datos) |
| **Evan** | `estadisticas.py`: submenú configurable de estadísticas | Análisis de resultados: estadísticas |
| **Isa** | `reportes.py`: submenú de reportes, ordenar, filtrar, exportar | Objetivos, Análisis de resultados: reportes, borrador de Conclusión del equipo |
| **Nico** | `graficas.py`: submenú de gráficas con matplotlib | Análisis de resultados: gráficas, **armado final y formato del PDF** |
| **Todos** | Probar los módulos de los demás | Conclusión individual + su parte de "Desarrollo del programa" (cómo funciona su módulo) |

Por qué así: Evan y Nico llevan la lógica y las gráficas (lo más pesado del programa); Bruno es la base de todos y por eso va primero; Isa y Roberto llevan más peso de redacción y coordinación.

## Contrato entre módulos (NO cambiar)

Los datos siempre viajan así:

| Nombre | Tipo | Qué es |
|---|---|---|
| `encabezados` | **tupla** | Nombres de las columnas: `("id", "fecha", "precio")` |
| `matriz` | **lista de listas** | Una lista por fila; números ya convertidos a `int`/`float` |
| `tipos` | lista | `"num"` o `"texto"` por columna |

Funciones que existen (en `datos.py`, dueño Bruno):
`cargar_csv(ruta)`, `detectar_tipos(matriz)`, `columnas_numericas(tipos)`, `columnas_texto(tipos)`, `obtener_columna(matriz, indice)`, `filtrar_filas(matriz, indice, valor)`

Funciones de ayuda (en `utils.py`, dueño Roberto):
`titulo(texto)`, `pausar()`, `pedir_opcion(mensaje, minimo, maximo)`, `pedir_texto(mensaje)`, `elegir_columna(encabezados, indices, mensaje)`, `imprimir_tabla(encabezados, filas, maximo_filas)`

Cada submenú tiene exactamente esta firma:
```python
estadisticas.menu_estadisticas(encabezados, matriz, tipos)   # Evan
reportes.menu_reportes(encabezados, matriz, tipos)           # Isa
graficas.menu_graficas(encabezados, matriz, tipos)           # Nico
```
Cada módulo puede agregar las funciones que quiera dentro de su archivo, pero no editar el de otro. Si necesitas una función nueva en `datos.py` o `utils.py`, pídesela a Bruno / Roberto.

## Dónde se cumple cada requisito de la rúbrica
| Requisito | Dónde |
|---|---|
| Menú con 3 opciones y submenús | `main.py` + los 3 submenús |
| 1 o 2 CSV | `datos.py` + opción 5 del menú (cargar otro CSV) |
| Usuario configura la estadística | `estadisticas.py` (elige columna y estadística) |
| `if` | Todos |
| `while` / `for` | Menús (`while`), recorridos de columnas (`for`) |
| Funciones | Todos |
| Listas | Columnas, resultados |
| **Matrices** | `matriz` (lista de listas); tablas de resumen en `reportes.py` |
| **Tuplas** | `encabezados`; pares `(valor, fila)` en rankings; rangos `(min, max)` |
| Librería leer archivos y graficar | `csv` (leer), `matplotlib` (graficar) |

## Fechas

| Cuándo | Qué |
|---|---|
| **Sáb 28 / Dom 29 nov** | Todos clonan el repo y corren `python src/main.py`. **Bruno propone 2-3 datasets** y el equipo elige el domingo. Todos leen su `instrucciones/<nombre>.md` y arrancan con `ejemplo.csv` |
| **Lun 30 nov** | Cada módulo en versión 1 funcionando con `ejemplo.csv`. Subir a su rama |
| **Mar 1 dic** | Dataset real cargado y todo probado con él. Roberto integra en `main` |
| **Mié 2 dic** | Cada quien termina su parte del reporte (borrador en `reporte/<nombre>.md`) |
| **Jue 3 dic** | Nico arma el PDF. Revisión cruzada: cada quien prueba el programa de otro. Roberto prepara el zip |
| **Vie 4 dic** | Entrega (confirmar hora en Canvas). Subir antes, no a la última hora |

## Dataset: cómo elegirlo
- CSV de entre 200 y 5,000 filas (más grande se pone lento y es difícil de revisar).
- Al menos **3 columnas numéricas** y **1-2 de categoría** (texto). Una fecha ayuda para gráficas de línea.
- Sin muchas celdas vacías. Pesa menos de 5 MB.
- Opción fácil: usar datos propios de ventas de ropa de Roberto (`ejemplo.csv` tiene la estructura). Si usan uno de Kaggle o datos.gob.mx, anotar la fuente para el marco teórico.

## Cómo se junta el reporte
1. Cada quien escribe lo suyo en `reporte/<nombre>.md` (con capturas en `reporte/img/`).
2. Roberto compila "Desarrollo del programa" con la parte de cada módulo.
3. Nico junta todo en un solo documento con formato uniforme y exporta el PDF.
4. Todos revisan el PDF final antes del viernes.

## Análisis por integrante (rúbrica: 2 columnas + 1 cruce por alumno)
Está en `src/analisis.py` (menú principal → opción 6). Datos: La Liga 2022-23 y 2023-24 (Football-Data.co.uk).

| Persona | Columnas | Pregunta |
|---|---|---|
| Roberto | goles_local, goles_visitante | ¿Se meten más goles de local o de visitante? |
| Bruno | tiros_local + tiros_visitante, goles_totales | ¿Cuántos tiros se necesitan por gol? |
| Evan | goles_totales, temporada | ¿Qué temporada tuvo más goles por partido? |
| Isa | resultado, local | ¿Qué equipos ganan más en casa? (top N configurable) |
| Nico | tiros_local, goles_local | ¿Más tiros significa más goles? (correlación) |

Cada quien: entender su función, correrla con las dos temporadas, tomar captura del resultado y la gráfica, y escribir su interpretación en "Análisis de resultados".

**Puntos extra:** opción 1 = menú 6 → 6 genera `salidas/conclusiones.txt` (9 conclusiones con datos). Opción 2 = las gráficas se guardan en `salidas/graficas/`. Decidir entre todos dónde aplicar los puntos y escribirlo al final de las conclusiones del reporte.
