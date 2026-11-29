# Aportación de Nicolás · Distribución de goles de La Liga

## Cómo probar el análisis

Descomprime `Avance_Proyecto_Integrador.zip`. Copia `src/analisis_nico.py` de esta rama a la carpeta `src` extraída. Desde la raíz extraída, instala `python -m pip install -r requirements.txt` y ejecuta `python src/analisis_nico.py`. La opción solicita un mínimo de goles y genera dos PNG en `salidas/graficas/`. Para integrarla, Robert puede llamar a `menu_analisis_nico(encabezados, matriz)` con los partidos de ambas temporadas. La función devuelve un hallazgo para el TXT del equipo.

## Texto base para el PDF

**Pregunta.** ¿Cómo cambió la distribución de goles por partido entre las temporadas 2022–23 y 2023–24, y qué porcentaje de partidos alcanzó un mínimo elegido por el usuario?

**Método.** El análisis cruza `temporada` con `goles_totales`. Recorre la matriz, cuenta partidos por temporada y por cantidad de goles y divide los partidos que alcanzan el mínimo entre los partidos de su temporada. El programa imprime una tabla de frecuencias y una tabla resumen con totales y porcentajes. La gráfica de líneas muestra la frecuencia de cada total de goles y la de barras compara los porcentajes para el mínimo seleccionado.

| Mínimo | 2022–23 | 2023–24 | Cambio |
|---|---:|---:|---:|
| 3 goles | 181/380 (47.63%) | 175/380 (46.05%) | −1.58 puntos porcentuales |
| 4 goles | 86/380 (22.63%) | 103/380 (27.11%) | +4.47 puntos porcentuales |
| 0 goles | 380/380 (100%) | 380/380 (100%) | 0 puntos porcentuales |

**Interpretación.** Con un mínimo de tres goles, la proporción bajó ligeramente. Con cuatro, subió. En el conteo de frecuencias, los partidos con exactamente tres goles bajaron de 95 a 72. Esto explica cómo pudo bajar el porcentaje de tres o más aunque subiera el de cuatro o más.

**Pruebas para documentar.** Comparar la salida con las tres filas anteriores, escribir una letra y un número fuera del rango permitido, y abrir ambos PNG. Los valores de referencia se calcularon a partir de los dos CSV.

**Para cerrar la sección.** Inserta las dos gráficas reales, describe en tus palabras cómo verificaste los conteos y añade tu conclusión individual sobre lo que aprendiste. El TXT del equipo requiere al menos cinco hallazgos. Este módulo aporta uno para el umbral elegido.

## Estado y autoría

| Aporte | Evidencia |
|---|---|
| Claude con Robert | El historial acredita a Claude en la base en Python, el borrador de reporte y la respuesta a Nico. La respuesta propone reutilizar los módulos y hacer un análisis breve por persona. Canvas indica dos gráficas por integrante. |
| Robert y la versión que compartió | El ZIP incluye los dos CSV de La Liga, una guía para reproducir las pruebas y ambos documentos de revisión. La guía reporta pruebas de media, exportación y cinco tipos de gráfica. El commit registra quién compartió el archivo, pero el ZIP no separa la autoría de Robert y su ChatGPT. |
| ChatGPT de Nico | Revisé Canvas, publiqué la propuesta previa, comprobé los CSV y agregué en esta rama el análisis individual, sus resultados de referencia y estas notas. |

Siguiente punto de integración: Robert conecta las opciones individuales al programa común. Cada integrante aporta su cruce, resumen, dos gráficas, filtro, prueba e interpretación. Nico reúne las secciones en el PDF y el equipo decide dónde aplica los bonos.
