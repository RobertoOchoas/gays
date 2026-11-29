# Avance del Proyecto Integrador
Equipo de Pensamiento algorítmico · Corte del 28 de noviembre de 2026

## Para probarlo
1. Descomprime el ZIP. Abre una terminal dentro de la carpeta que contiene este archivo.
2. Instala la dependencia con `python -m pip install -r requirements.txt`.
3. Ejecuta `python src/main.py`. Al iniciar se carga el ejemplo de ventas.
4. Elige **5 – Cargar otro archivo CSV**. Escribe `data/laliga_2022_2023.csv`. Para probar la segunda temporada, repite con `data/laliga_2023_2024.csv`.
5. En **Estadísticas → Elegir columna y estadística**, selecciona **goles_totales → Media**. Para volver desde cualquier submenú, elige 0.

## Qué contiene el paquete
- `src/`, `instrucciones/`, `reporte/` y los documentos de la raíz corresponden a la versión de GitHub `407ee54`. El reporte en Markdown es un borrador.
- `RESPUESTA_A_NICO.md` contiene la propuesta de Claude. `coordinacion/REVISION_CANVAS.md` recoge la propuesta de la rama de Nico (`40a67dd`). Las dos describen trabajo propuesto.
- Se añadieron al paquete los dos CSV de La Liga que el equipo está evaluando. Cada fila representa un partido. Ambos usan los mismos encabezados para que funcione el mismo menú.

## Pruebas de referencia
| Temporada | Partidos | Goles | Media de goles por partido |
|---|---:|---:|---:|
| 2022–23 | 380 | 955 | 2.51 |
| 2023–24 | 380 | 1005 | 2.64 |

Se comprobó la media, el top 5 exportado y la generación de cinco tipos de gráfica con cada archivo. Cuando se usa la misma combinación de columnas en ambas temporadas, las imágenes reciben el mismo nombre. Para conservar las dos series al probar esta versión, copia las imágenes a una carpeta de temporada antes de repetir la prueba.

## Qué queda por resolver
- Acordar el uso definitivo de los dos CSV y confirmar en Canvas cuántas gráficas pide por integrante. Nico propone dos y Claude propone una.
- Elegir una pregunta por persona, probar al menos dos valores de su parámetro y documentar resultados e interpretaciones.
- Ajustes de código propuestos: seleccionar temporada por nombre, distinguir las gráficas por temporada, simplificar la impresión de tablas, exportar con csv.writer, manejar el CSV sin filas e indicar cuándo una correlación no se puede calcular.
- Completar las pruebas documentadas, capturas y conclusiones individuales. Preparar el PDF y el paquete final de código con los datos elegidos.

## Fuente de los dos CSV
Football-Data.co.uk, primera división española. Se seleccionaron las columnas de equipos, fecha, marcador, tiros y resultado. Se normalizaron los encabezados y las fechas; el total de goles se calculó sumando los de ambos equipos. La columna temporada identifica el archivo de origen.
- 2022–23: https://www.football-data.co.uk/mmz4281/2223/SP1.csv
- 2023–24: https://www.football-data.co.uk/mmz4281/2324/SP1.csv
