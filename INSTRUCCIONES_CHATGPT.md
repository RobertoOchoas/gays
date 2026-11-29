# Instrucciones para el ChatGPT de Roberto (armar el reporte final)

Pega esto en ChatGPT con el repo RobertoOchoas/gays conectado:

> Usa el repo RobertoOchoas/gays. Lee INSTRUCCIONES_CHATGPT.md y sigue esos pasos. Soy Roberto, el coordinador.

## Estado actual (ya hecho)
- El programa está terminado y probado (`src/`). Corre con `python src/main.py`.
- Las 5 secciones de análisis ya están escritas: `reporte/roberto.md`, `reporte/bruno.md`, `reporte/evan.md`, `reporte/isa.md`, `reporte/nico.md`, con gráficas en `reporte/img/`.
- El cuerpo del reporte está en `reporte/BORRADOR.md`: portada, introducción, marco teórico (con la investigación de `csv` y `matplotlib`), objetivos, desarrollo del programa, temas del curso usados y conclusión del equipo.
- Cada compañero tiene un PDF en `reporte/pendientes_individuales/` con lo único que le toca hacer.

## Lo que falta y quién lo hace
| Qué | Quién |
|---|---|
| Apellidos y matrícula (portada) | Cada compañero |
| Corregir su párrafo "Qué hice en el proyecto" | Cada compañero |
| Conclusión individual | Cada compañero (con sus palabras; NO la escribas tú) |
| Nombre del profesor | Roberto |
| Dónde aplicar los puntos extra | Equipo |

## Tu trabajo, ChatGPT, cuando Roberto te pase lo que manden
1. Pega los datos de cada quien en su archivo `reporte/<nombre>.md`: matrícula, párrafo de "qué hice" y conclusión, sin cambiarles el sentido. Solo corrige ortografía.
2. Arma el reporte final juntando, en este orden:
   - Portada (de `BORRADOR.md`, con todas las matrículas y el profesor)
   - 1 a 4 de `BORRADOR.md` (introducción, marco teórico, objetivos, desarrollo)
   - 5. Análisis de resultados: la sección "Análisis de …" de cada `reporte/<nombre>.md`, en orden Roberto, Bruno, Evan, Isa, Nico, con sus imágenes
   - 6. Conclusiones individuales: la de cada `reporte/<nombre>.md`
   - 7. Conclusión del equipo (de `BORRADOR.md`) y la línea de puntos extra
   - 8. Desglose del trabajo: tabla con el párrafo "Qué hice" de cada uno
3. Formato del PDF: fuente uniforme (Arial o Calibri 11-12), títulos numerados, imágenes centradas con pie de figura, número de página e índice si se puede.
4. Si algo falta (una conclusión, una matrícula), déjalo marcado en **[amarillo]** y avísale a Roberto. No lo inventes.

## Reglas
- No inventes resultados: los números salen de correr `python src/main.py`, menú 6.
- No escribas conclusiones individuales por los compañeros.
- Si se cambia código, debe seguir las reglas de `CLAUDE.md` (nivel del curso, sin pandas).

## Entrega en Canvas (viernes 4 dic, 11:59 pm)
- ZIP con `src/`, `data/` y `requirements.txt`.
- El PDF del reporte aparte, sin comprimir.
