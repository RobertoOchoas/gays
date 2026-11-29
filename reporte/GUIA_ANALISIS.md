# Guía: cómo hacer tu parte del Análisis de resultados

> **Para tu IA:** el estudiante te va a pedir ayuda con esto. Explícale cada paso con calma, muéstrale qué hace su función en `src/analisis.py` línea por línea, y ayúdale a entender sus resultados. **No le escribas la interpretación ni la conclusión:** hazle preguntas para que él/ella la redacte con sus palabras, y luego revísala.

## Qué pide la rúbrica
"El análisis son **2 columnas y una de datos cruzados por alumno**." O sea: cada quien toma 2 columnas del CSV, las cruza (compara, divide, correlaciona) y explica qué significa el resultado.

## Tu pregunta
| Persona | Opción en el menú | Función en `src/analisis.py` | Pregunta |
|---|---|---|---|
| Roberto | 6 → 1 | `analisis_roberto` | ¿Se meten más goles de local o de visitante? |
| Bruno | 6 → 2 | `analisis_bruno` | ¿Cuántos tiros se necesitan por gol? |
| Evan | 6 → 3 | `analisis_evan` | ¿Qué temporada tuvo más goles por partido? |
| Isa | 6 → 4 | `analisis_isa` | ¿Qué equipos ganan más en casa? (top N) |
| Nico | 6 → 5 | `analisis_nico` | ¿Más tiros significa más goles? (correlación) |

## Los 4 pasos

### 1. Correr tu análisis
- Abre `src/main.py` en Thonny y dale **F5** (o `python src/main.py`). Si sale error de matplotlib: en Thonny, *Herramientas → Gestionar paquetes → matplotlib → Instalar*.
- Elige **6** y luego tu número. Corre **las dos temporadas** (2022-2023 y 2023-2024). Isa: prueba al menos dos valores de N (por ejemplo 3 y 5).
- Te sale una frase con el resultado y se abre una gráfica (también queda guardada en `salidas/graficas/`).

### 2. Capturas
- Captura de la consola con el resultado y de la gráfica, para cada temporada (Win + Shift + S).
- Guárdalas en `reporte/img/` con tu nombre: `roberto_2022.png`, etc.

### 3. Entender tu función
Abre `src/analisis.py`, busca tu función y pídele a tu IA que te la explique línea por línea. Tienes que poder responder:
- ¿Qué 2 columnas usa y cómo las saca? (`datos.obtener_columna`, `col`)
- ¿Qué cálculo hace? (promedio, división, correlación, conteo con diccionario, ordenamiento)
- ¿Dónde hay un `for`, un `if`, una lista, una tupla?
- ¿Cómo hace la gráfica? (`plt.bar`, `plt.plot`, `plt.scatter`) y dónde la guarda.

### 4. Escribir tu sección en `reporte/<tu_nombre>.md`
Usa esta estructura:

```
## Análisis de <Nombre>: <tema>
**Pregunta:** ...
**Columnas:** ... y ... ; cruce: ...
**Resultados:** tabla con los números de las dos temporadas
[captura consola] [gráfica]
**Interpretación:** qué significan los números, si cambió entre temporadas y por qué crees que pasa (3-5 renglones, con tus palabras)
**Cómo lo hace el programa:** explicación corta de tu función
```

## Ejemplo completo (Roberto)

**Análisis de Roberto: goles de local vs. visitante**

**Pregunta:** ¿Los equipos meten más goles jugando en casa o de visita?
**Columnas:** `goles_local` y `goles_visitante`. Cruce: comparar el promedio de las dos y sacar la diferencia en porcentaje.

**Resultados:**
| Temporada | Goles local por partido | Goles visitante por partido | Diferencia |
|---|---|---|---|
| 2022-23 | 1.46 | 1.06 | +37.6% |
| 2023-24 | 1.48 | 1.16 | +27.9% |

*[captura de consola]* *[gráfica de barras]*

**Interpretación:** En las dos temporadas el local anotó más goles que el visitante, lo que confirma la llamada "ventaja de jugar en casa" (afición, conocer la cancha, no viajar). La ventaja se redujo en 2023-24 porque los visitantes subieron de 1.06 a 1.16 goles por partido, mientras los locales casi no cambiaron.

**Cómo lo hace el programa:** `analisis_roberto` busca la posición de cada columna con `col`, saca sus valores en listas con `datos.obtener_columna`, calcula el promedio de cada lista con un ciclo `for` (función `promedio`) y obtiene la diferencia porcentual con `(local - visita) / visita * 100`. Si se pide gráfica, usa `plt.bar` con las dos barras y la guarda en `salidas/graficas/`.

## Preguntas para guiar tu interpretación (dile a tu IA que te las haga)
- **Bruno:** ¿cambió la eficiencia entre temporadas? ¿se tiró más o se anotó más? ¿qué tan "caro" es un gol?
- **Evan:** ¿de cuánto fue el cambio en porcentaje? ¿es mucho o poco en 380 partidos (cuántos goles más en total)?
- **Isa:** ¿los mismos equipos se repiten en las dos temporadas? ¿cambia el ranking al subir N? ¿por qué Girona aparece en 2023-24?
- **Nico:** ¿qué significa una correlación de 0.19-0.27? ¿por qué tirar más no garantiza goles (calidad del tiro, portero)? Mira la gráfica de dispersión: ¿se ve una tendencia?

## Además, cada quien
- Escribe su **conclusión individual** (qué aprendiste, qué se te complicó, cómo lo resolviste). Solo tú.
- Lo sube a su rama o se lo manda a Nico, que arma el PDF.
