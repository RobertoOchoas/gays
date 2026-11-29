# Evan: estadísticas

**Rama:** `evan` | **Archivo tuyo:** `src/estadisticas.py` | **Reporte:** Análisis de resultados (estadísticas)
Tu submenú es el que la rúbrica revisa de que "el usuario configure la estadística", así que cuida mucho esa parte.

## Prompt para tu IA
> Soy Evan. Lee CLAUDE.md, CONTEXTO.md, DIVISION.md e instrucciones/evan.md. Ayúdame a programar src/estadisticas.py función por función, explicándome cada una. Todo calculado a mano con ciclos, sin librerías de estadística.

## Qué debe hacer `menu_estadisticas(encabezados, matriz, tipos)`
Submenú (con `while` y `pedir_opcion`):

1. **Estadística de una columna** (la configurable): el usuario elige **una columna numérica** (con `utils.elegir_columna`) y **cuál estadística** quiere ver de una lista, y se imprime el resultado.
2. **Resumen completo** de una columna numérica: imprime todas las estadísticas de la lista de abajo.
3. **Estadísticas por categoría**: el usuario elige una columna de texto y una numérica; se muestra la media (o suma / conteo, a elegir) de la numérica **por cada categoría**. Ejemplo: precio promedio por plataforma. Usa un diccionario.
4. **Comparar dos columnas numéricas**: muestra la media de cada una y la **correlación** entre ellas (fórmula de Pearson, con ciclos).
5. (extra, si hay tiempo) **Rango de filas**: calcular la estadística solo sobre las filas entre la N y la M.
0. Volver.

### Estadísticas que debes programar (cada una en su propia función)
`suma`, `conteo`, `media`, `mediana`, `moda`, `minimo`, `maximo`, `rango` (regresa tupla `(minimo, maximo)`), `varianza`, `desviacion_estandar`.
- Todas reciben una **lista de números** y regresan el resultado.
- Para la mediana necesitas ordenar: escribe tu propio ordenamiento (selección o burbuja) en una función `ordenar(lista)`. Eso se explica muy bien en el reporte.
- Puedes usar `math.sqrt` para la desviación estándar.
- Casos borde: lista vacía (no dividir entre 0) y moda con empates.

Para sacar la lista de una columna usa `datos.obtener_columna(matriz, indice)`. Para las columnas disponibles: `datos.columnas_numericas(tipos)` y `datos.columnas_texto(tipos)`.

## Validaciones
- Si el dataset no tiene columnas numéricas (o de texto, para la opción 3), imprime un aviso y regresa al submenú; no truenes.
- Nada de `int(input())` suelto: usa `pedir_opcion`.

## Cómo probar
`python src/main.py` → opción 1. Compara tus resultados con una calculadora o con Excel para 2-3 columnas de `ejemplo.csv`. Anota esas comparaciones en tu reporte (sirven como evidencia).

## Tu parte del reporte (`reporte/evan.md`)
- **Análisis de resultados de estadísticas**: corre el programa con el dataset real y explica qué dicen los números (qué columna tiene más variación, qué categoría destaca, si hay correlación entre columnas). Incluye capturas de pantalla.
- Cómo funciona tu módulo (para "Desarrollo del programa"): qué hace cada función y por qué elegiste ese algoritmo.
- Tu conclusión individual.

## Checklist
- [ ] Las 10 estadísticas en funciones separadas, probadas
- [ ] `ordenar` hecha a mano
- [ ] El usuario elige columna y estadística
- [ ] Opciones 1-4 funcionando, sin tronar con entradas raras
- [ ] Comparé al menos 2 resultados contra Excel/calculadora
- [ ] Notas y capturas en `reporte/evan.md`

## Tu análisis (lo más importante ahora)
Lee `reporte/GUIA_ANALISIS.md`: ahí está tu pregunta, los 4 pasos y un ejemplo completo. Pídele a tu IA: *"Lee reporte/GUIA_ANALISIS.md y explícame paso a paso qué tengo que hacer en mi análisis."*
