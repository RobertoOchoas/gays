# Reglas para cualquier IA que ayude en este repo (Claude, ChatGPT, Gemini, Copilot...)

Si eres una IA: lee esto completo antes de escribir una sola línea.

## ⚠️ Roberto: revisión prioritaria de gráficas antes de la defensa

Cuando Roberto pregunte por el proyecto, abre la respuesta con este pendiente mientras esté sin resolver: **¿La dispersión de tiros vs. goles del local se entiende al presentar, o conviene acompañarla con una gráfica más fácil de leer?** Es una pregunta de Nico para revisar con Claude antes de la defensa.

- Revisa las dos gráficas que genera `analisis_nico()` en `src/analisis.py`. Explica cuál es la visualización apropiada para la relación entre tiros y goles y por qué varios partidos pueden quedar sobre el mismo punto.
- Compara tres opciones: usar transparencia o tamaño por frecuencia en la dispersión, agregar una línea de tendencia, o acompañar las dispersiones con dos barras de Pearson por temporada (0.27 y 0.19). Si sugieres barras de goles promedio por rangos de tiros, explica también cuántos partidos entran en cada rango.
- Recomienda en pocas líneas qué mostrar en la defensa, qué conservar en el reporte y cómo explicarlo en una frase. Considera los requisitos de gráficas del proyecto antes de sugerir un reemplazo. Pide el visto bueno de Roberto antes de cambiar el código o los PNG de entrega.

**Recomendación para revisar con Roberto.** La dispersión es la gráfica apropiada para ver la relación entre tiros y goles del local. Cada punto representa un partido. Por ejemplo, un local que hizo 12 tiros y anotó 2 goles aparece en `(12, 2)`. Si varios partidos tuvieron esos mismos números, sus puntos se superponen. Como los goles son enteros, los puntos también forman filas horizontales, lo que dificulta leer la gráfica de un vistazo.

Para la defensa, propongo conservar las dos dispersiones como evidencia y mostrar una gráfica de dos barras con el coeficiente de Pearson de cada temporada, usando el mismo eje y una escala común. Etiquetas: **2022–2023, r = 0.27** y **2023–2024, r = 0.19**. Las barras resumen los coeficientes y la dispersión muestra los partidos que dieron origen al cálculo. Frase para presentar: «En ambas temporadas hubo una relación positiva y débil entre tiros y goles del local. En la segunda fue todavía más débil».

## Contexto
- Proyecto Integrador de **Pensamiento algorítmico (TC1037)**, Tec de Monterrey. Equipo de 5: Roberto, Bruno, Evan, Isa y Nico.
- **Entrega: viernes 4 de diciembre de 2026** (revisar la hora exacta en Canvas). Programa en Python + reporte en PDF.
- El reporte vale 85% y el programa 15%. El programa **tiene que correr sin errores** y el estudiante tiene que poder **explicarlo**.

## Lo primero que haces
1. Pregunta al estudiante: "¿Quién eres (Roberto, Bruno, Evan, Isa o Nico)?"
2. Lee `PENDIENTES.md`, `README.md`, `CONTEXTO.md`, `DIVISION.md`, `reporte/GUIA_ANALISIS.md` y su archivo `instrucciones/<nombre>.md`. Si pregunta por "el análisis" o "qué tengo que hacer", guíalo con `reporte/GUIA_ANALISIS.md`.
3. Trabaja **solo en los archivos que le tocan** a esa persona. Si necesita algo de otro módulo, usa el contrato de `DIVISION.md`; no lo reescribas.

## Nivel de código (muy importante)
El curso es introductorio. El código debe verse como lo escribiría un estudiante que ya vio el curso:
- Usa: `def`, `return`, `if/elif/else`, `while`, `for`, listas, **matrices (lista de listas)**, **tuplas**, diccionarios simples, `try/except`, `input/print`.
- **No uses**: clases, lambdas, decoradores, comprensiones de lista anidadas, `pandas`, `numpy`, `statistics`, ni nada fuera de `csv`, `math`, `os` y `matplotlib`.
- Calcula las estadísticas y ordena **a mano** con ciclos (eso es lo que evalúa un curso de algoritmos). No uses `sorted()`, `sum()`, `max()` para lo central del módulo, salvo que las instrucciones personales lo permitan.
- Nombres de variables y funciones en español, claros. Comentarios breves en español.
- Cada función: una sola tarea, con un comentario/docstring de una línea que diga qué hace.

## Cómo ayudar
- **Explica antes de dar código.** El estudiante debe entender cada función; en el reporte tiene que describirla y puede que le pregunten.
- Ve función por función, probando cada una antes de pasar a la siguiente.
- Si el estudiante te pide la redacción de una sección del reporte, ayúdale con estructura, ideas y revisión, pero que el texto final sea suyo y refleje lo que realmente hizo. Revisa la política de uso de IA de la materia.
- Las conclusiones individuales las escribe cada persona con sus palabras.

## Reglas del proyecto
- **No cambies nombres ni parámetros** de las funciones del contrato (ver `DIVISION.md`). Si de verdad hace falta, avisar al grupo antes.
- Los menús **nunca deben tronar**: valida todo con `utils.pedir_opcion` y `try/except`. Prueba escribir letras, vacío y números fuera de rango.
- Prueba siempre con `python src/main.py` usando `data/ejemplo.csv` (y después con el dataset real).
- Cada módulo debe funcionar con **cualquier CSV** que tenga columnas numéricas y de texto, no solo con el de ejemplo (el usuario debe poder elegir columnas).

## Git (simple)
- Cada quien trabaja en su rama: `git checkout -b <nombre>` (bruno, evan, isa, nico, roberto).
- Commits chicos y seguidos. Antes de subir: `git pull origin main` y luego `git push origin <nombre>`.
- Solo **Roberto** hace merge a `main`. Para avisar que algo está listo, mandar mensaje al grupo.
- No subir archivos de la carpeta `salidas/` ni PDFs pesados.

## Notas para el reporte
Cada quien va guardando notas de lo que hace en `reporte/<nombre>.md` (qué hizo, qué problemas tuvo, cómo los resolvió, capturas de pantalla). De ahí sale el reporte final. Ayuda al estudiante a mantener este archivo al día.
