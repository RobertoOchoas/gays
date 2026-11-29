# Roberto: coordinación, menú principal e integración

**Rama:** `roberto` | **Archivos tuyos:** `src/main.py`, `src/utils.py`, README/DIVISION | **Reporte:** Portada, Introducción, Desglose del trabajo por integrante, compilar "Desarrollo del programa"

## Prompt para tu IA
> Soy Roberto. Lee CLAUDE.md, CONTEXTO.md, DIVISION.md e instrucciones/roberto.md. Ayúdame a revisar main.py y utils.py, integrar las ramas de los demás y preparar la entrega.

## Código
1. `main.py` y `utils.py` ya corren. Léelos completos: en la defensa te toca explicar cómo se une todo.
2. **Mejoras tuyas**: mensaje de bienvenida y despedida, mostrar el nombre del archivo cargado en el menú, opción de cargar un **segundo CSV** (si el dataset final usa 2 archivos), y que `ver_info` muestre bien columnas largas.
3. **Integración**: cuando alguien avise que su módulo está listo, haz merge de su rama a `main` y corre el programa completo. Si algo truena, avisa a esa persona con el error exacto.
4. **Prueba final** (jueves): ejecutar el programa en otra computadora desde cero (`git clone`, `pip install -r requirements.txt`, `python src/main.py`) y recorrer **todas** las opciones con entradas raras.
5. **Entrega**: armar el zip con `src/`, `data/` y `requirements.txt` (o los archivos que pida Canvas), más el PDF.

## Coordinación
- Hoy: mandar el link del repo al grupo y que cada quien confirme que corrió `python src/main.py`.
- Domingo: que se elija el dataset (Bruno propone opciones).
- Revisar la **rúbrica de Canvas** del Proyecto Integrador y checar contra `DIVISION.md` que no falte nada. Si algo no coincide, ajustar el reparto.
- Lunes, martes, miércoles: preguntar el avance de cada quien en la mañana.

## Tu parte del reporte (`reporte/roberto.md`)
- **Portada**: nombre del proyecto, materia, profesor, equipo con matrículas, fecha.
- **Introducción**: de qué trata el proyecto, qué dataset usan, qué hace el programa y cómo está organizado el reporte.
- **Desarrollo del programa**: tu parte (estructura de archivos, cómo fluye el menú principal) y compilar la de cada compañero.
- **Desglose del trabajo por integrante**: tabla con qué hizo cada quien (código y reporte), basada en `DIVISION.md`.
- Tu conclusión individual.

## Checklist
- [ ] Todos corrieron el programa desde su compu
- [ ] Dataset elegido
- [ ] Revisé la rúbrica de Canvas contra DIVISION.md
- [ ] Merges de las 4 ramas y programa completo probado
- [ ] Prueba en computadora limpia
- [ ] Zip y PDF listos antes del viernes

## Tu análisis (lo más importante ahora)
Lee `reporte/GUIA_ANALISIS.md`: ahí está tu pregunta, los 4 pasos y un ejemplo completo. Pídele a tu IA: *"Lee reporte/GUIA_ANALISIS.md y explícame paso a paso qué tengo que hacer en mi análisis."*
