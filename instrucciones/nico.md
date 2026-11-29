# Nico: gráficas + armado final del PDF

**Rama:** `nico` | **Archivo tuyo:** `src/graficas.py` | **Reporte:** Análisis de resultados (gráficas) + **armado y formato del PDF final**

## Prompt para tu IA
> Soy Nico. Lee CLAUDE.md, CONTEXTO.md, DIVISION.md e instrucciones/nico.md. Ayúdame a programar src/graficas.py función por función con matplotlib, explicándome cada una.

## Preparación
`pip install matplotlib`. Prueba que funciona: `python -c "import matplotlib; print(matplotlib.__version__)"`.

## Qué debe hacer `menu_graficas(encabezados, matriz, tipos)`
Submenú (con `while` y `pedir_opcion`). Cada gráfica debe: pedir al usuario qué columnas usar, tener **título, etiquetas de ejes y leyenda cuando aplique**, guardarse como PNG en `salidas/graficas/` y también mostrarse con `plt.show()`.

1. **Barras**: una columna de texto (categorías) y una numérica; el usuario elige si quiere **suma, promedio o conteo** por categoría. Los cálculos por categoría los haces tú con un diccionario o listas (sin pandas).
2. **Línea**: una columna numérica a lo largo de las filas (o eje X = otra columna numérica/fecha si el dataset lo permite).
3. **Dispersión (scatter)**: dos columnas numéricas elegidas por el usuario.
4. **Histograma**: una columna numérica; el usuario elige cuántos intervalos (bins).
5. **Pastel**: conteo (o suma) por categoría. Si hay más de 8 categorías, agrupa las menores en "Otros".
0. Volver.

## Detalles importantes
- Crea la carpeta con `os.makedirs("salidas/graficas", exist_ok=True)`.
- Nombres de archivo claros: `barras_categoria_precio.png`, etc.
- Si `plt.show()` no abre ventana (por ejemplo en algunas terminales), la imagen igual debe guardarse y se debe imprimir la ruta.
- Usa `datos.obtener_columna`, `datos.columnas_numericas`, `datos.columnas_texto` y `utils.elegir_columna`. **No uses pandas.**
- Si falta tipo de columna necesaria, avisa y regresa al submenú.
- Cierra cada figura con `plt.close()` para no acumular memoria.

## Tu parte del reporte (`reporte/nico.md`)
- **Análisis de resultados de gráficas**: con el dataset real, genera las 5 gráficas e interpreta cada una (qué patrón se ve, qué categoría domina, outliers). Pega las imágenes en `reporte/img/` y menciónalas.
- Cómo funciona tu módulo (para "Desarrollo del programa").
- Tu conclusión individual.

## Armado final del PDF (jueves 3 dic)
1. Junta las secciones de todos en este orden: portada, introducción, marco teórico, objetivos, desarrollo del programa, análisis de resultados (estadísticas, reportes, gráficas), conclusiones individuales, conclusión del equipo, desglose del trabajo por integrante.
2. Formato uniforme (misma fuente, títulos, numeración de páginas, índice si se puede). Word o Google Docs, exportar a **PDF**.
3. Manda el PDF al grupo para revisión y corrige lo que digan.

## Checklist
- [ ] 5 gráficas funcionando y guardando PNG
- [ ] Todas con título, ejes y etiquetas legibles
- [ ] No truena con entradas raras
- [ ] Interpretación de cada gráfica en `reporte/nico.md`
- [ ] PDF final armado y revisado

## Tu análisis (lo más importante ahora)
Lee `reporte/GUIA_ANALISIS.md`: ahí está tu pregunta, los 4 pasos y un ejemplo completo. Pídele a tu IA: *"Lee reporte/GUIA_ANALISIS.md y explícame paso a paso qué tengo que hacer en mi análisis."*
