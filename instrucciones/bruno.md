# Bruno: datos + dataset

**Rama:** `bruno` | **Archivo tuyo:** `src/datos.py` | **Reporte:** Marco teórico + descripción del dataset
Todos dependen de tu módulo, así que tu versión 1 va primero.

## Prompt para tu IA
> Soy Bruno. Lee CLAUDE.md, CONTEXTO.md, DIVISION.md e instrucciones/bruno.md. Ayúdame a mejorar src/datos.py paso a paso, explicándome cada función.

## Tu tarea de código
`datos.py` ya tiene una v0 que funciona. Léela, entiéndela y mejórala **sin cambiar nombres ni parámetros** de las funciones existentes:

1. **Vacíos y errores**: que `cargar_csv` no truene con celdas vacías, espacios extra, archivo vacío o sin encabezados. Si el archivo no existe o está mal, que `main.py` pueda avisar (ya atrapa `FileNotFoundError`, `OSError` e `IndexError`).
2. **Separador**: algunos CSV usan `;` en vez de `,`. Haz que detecte cuál usa (mirando la primera línea).
3. **Tipos**: revisa que `detectar_tipos` clasifique bien. Una columna de fechas (`2026-01-05`) debe quedar como `"texto"`; una columna con números y unas pocas celdas vacías debe seguir siendo `"num"`.
4. **Funciones nuevas** (agrégalas, son para los demás):
   - `valores_unicos(matriz, indice)` → lista de valores sin repetir de una columna (para categorías).
   - `contar_valores(matriz, indice)` → diccionario `{valor: cantidad}`.
   - `cargar_dos_csv(ruta1, ruta2)` → regresa dos resultados `(encabezados, matriz)` por si el dataset final usa 2 archivos (opcional).
5. **Pruebas**: crea `src/prueba_datos.py` con `print`s que prueben cada función con `data/ejemplo.csv` y el CSV real.

Avisa al grupo en cuanto subas tu v1 (meta: **lunes 30 nov temprano**).

## Dataset (esto es urgente: hoy/mañana)
1. Busca **2 o 3 opciones** de CSV (Kaggle, datos.gob.mx, datos abiertos, o ventas propias de Roberto). Criterios en `DIVISION.md` sección "Dataset".
2. Manda al grupo nombre, fuente, filas, columnas y por qué sirve. **El domingo se elige uno.**
3. Guarda el CSV elegido en `data/` y avisa a todos.

## Tu parte del reporte (`reporte/bruno.md`)
- **Marco teórico**: qué es un algoritmo, qué es un CSV, qué son listas/matrices/tuplas, qué son estadística descriptiva, reportes y gráficas, y la librería usada. Con fuentes citadas (formato que pida la materia).
- **Descripción del dataset**: de dónde sale, cuántas filas/columnas, y una tabla con cada columna (nombre, tipo, qué significa).
- Cómo funciona `datos.py` (para "Desarrollo del programa").
- Tu conclusión individual (con tus palabras, al final).

## Checklist
- [ ] Leí y entiendo cada función de `datos.py`
- [ ] Maneja vacíos y errores sin tronar
- [ ] Funciones nuevas listas y probadas
- [ ] Dataset elegido, en `data/`, con fuente anotada
- [ ] Notas del reporte en `reporte/bruno.md`

## Tu análisis (lo más importante ahora)
Lee `reporte/GUIA_ANALISIS.md`: ahí está tu pregunta, los 4 pasos y un ejemplo completo. Pídele a tu IA: *"Lee reporte/GUIA_ANALISIS.md y explícame paso a paso qué tengo que hacer en mi análisis."*
