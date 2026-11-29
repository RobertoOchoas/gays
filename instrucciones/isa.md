# Isa: reportes

**Rama:** `isa` | **Archivo tuyo:** `src/reportes.py` | **Reporte:** Objetivos + Análisis de resultados (reportes) + borrador de la Conclusión del equipo

## Prompt para tu IA
> Soy Isa. Lee CLAUDE.md, CONTEXTO.md, DIVISION.md e instrucciones/isa.md. Ayúdame a programar src/reportes.py función por función, explicándome cada una. Ordenar y filtrar hechos a mano con ciclos.

## Qué debe hacer `menu_reportes(encabezados, matriz, tipos)`
Submenú (con `while` y `pedir_opcion`):

1. **Reporte general**: número de filas y columnas, lista de columnas con su tipo y, para cada columna numérica, su mínimo y máximo (como tupla `(min, max)`).
2. **Top N**: el usuario elige una columna numérica, cuántos registros (N) y si quiere los **mayores o menores**. Se imprimen esas filas completas con `utils.imprimir_tabla`. Ordena con **tu propio algoritmo** (selección o burbuja) sobre una lista de tuplas `(valor, fila)`.
3. **Filtrar**: el usuario elige una columna de texto y uno de sus valores (muestra los disponibles con `datos.valores_unicos` o con un ciclo propio); se imprimen las filas que coinciden (`datos.filtrar_filas`). Opcional: filtro numérico (mayor que / menor que un valor).
4. **Reporte por categoría**: el usuario elige una columna de texto y una numérica; se arma una **matriz resumen** (lista de listas) con una fila por categoría: `[categoría, cantidad, suma, promedio]`, y se imprime con `imprimir_tabla`.
5. **Exportar**: guarda el último reporte generado en un archivo `.txt` o `.csv` dentro de `salidas/` (crea la carpeta con `os.makedirs("salidas", exist_ok=True)`) y avisa dónde quedó.
0. Volver.

## Detalles
- Guarda el último reporte en una variable (texto o matriz) para poder exportarlo en la opción 5.
- Si no hay columnas numéricas o de texto cuando se necesiten, avisa y regresa al submenú.
- Valida todo con `pedir_opcion`; N debe estar entre 1 y el número de filas.
- Si falta una función en `datos.py` (por ejemplo `valores_unicos`), Bruno la está agregando: revisa su rama o pídesela.

## Cómo probar
`python src/main.py` → opción 2, con `ejemplo.csv` y luego con el dataset real. Prueba N = 0, N muy grande, letras, y archivo sin columnas de texto.

## Tu parte del reporte (`reporte/isa.md`)
- **Objetivos**: 1 objetivo general y 3-4 específicos del proyecto (qué pretende el programa, con qué datos, para qué sirve). Redáctalos con verbos en infinitivo y que sean medibles.
- **Análisis de resultados de reportes**: con el dataset real, ¿qué muestran el Top N, el reporte por categoría y los filtros? ¿Qué conclusiones del negocio/tema salen? Incluye capturas.
- Cómo funciona tu módulo (para "Desarrollo del programa"), incluyendo cómo ordenas y dónde usas tuplas y matrices.
- **Borrador de la Conclusión del equipo** (se termina el jueves entre todos).
- Tu conclusión individual.

## Checklist
- [ ] Opciones 1-5 funcionando
- [ ] Ordenamiento hecho a mano
- [ ] Exportar genera archivo en `salidas/`
- [ ] No truena con entradas raras
- [ ] Objetivos redactados
- [ ] Notas y capturas en `reporte/isa.md`

## Tu análisis (lo más importante ahora)
Lee `reporte/GUIA_ANALISIS.md`: ahí está tu pregunta, los 4 pasos y un ejemplo completo. Pídele a tu IA: *"Lee reporte/GUIA_ANALISIS.md y explícame paso a paso qué tengo que hacer en mi análisis."*
