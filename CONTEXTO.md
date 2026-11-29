# Contexto completo del proyecto

Este archivo junta todo lo que sabemos del Proyecto Integrador, para que cualquier persona (o IA) del equipo tenga el panorama completo sin tener que preguntar.

## Datos generales
- **Materia:** Pensamiento algorítmico (TC1037), Tec de Monterrey.
- **Actividad en Canvas:** Proyecto Integrador, 100 pts. [Entrega Proyecto Integrador](https://experiencia21.tec.mx/courses/697959/assignments/23936993) (hay que iniciar sesión con la cuenta del Tec).
- **Fecha de entrega:** viernes 4 de diciembre de 2026. La hora exacta hay que confirmarla en Canvas.
- **Equipo (5):** Roberto, Bruno, Evan, Isa, Nico.

## Qué hay que entregar
1. **El programa en Python** con todos los archivos que necesite. Si son más de 4 archivos, va en un zip.
2. **El reporte en PDF.**

## Peso de la calificación
| Entregable | Peso |
|---|---|
| Reporte | **85%** |
| Programa | **15%** |

El reporte es casi toda la calificación. El programa tiene que correr sin errores y tenemos que poder explicarlo, pero lo que más pesa es el reporte bien hecho.

## Requisitos del programa
- Un **menú con al menos 3 opciones: estadísticas, reportes y gráficas**. Cada una con su **submenú**.
- Usa **1 o 2 archivos CSV**.
- El **usuario debe poder configurar qué estadística quiere ver**.
- Debe usar: `if`, `while`/`for`, **funciones**, **listas, matrices y tuplas**.
- Debe usar **una librería para leer archivos y graficar** (nosotros: `csv` para leer y `matplotlib` para graficar).

## Secciones del reporte
1. Portada
2. Introducción
3. Marco teórico
4. Objetivos
5. Desarrollo del programa
6. Análisis de resultados
7. Conclusión individual (una por persona)
8. Conclusión del equipo
9. Desglose del trabajo por integrante

Quién escribe cada sección está en [DIVISION.md](DIVISION.md).

## Lo que todavía NO sabemos (hay que confirmarlo en Canvas)
- La **rúbrica completa** (cuántos puntos vale cada sección del reporte y del programa).
- La **hora límite** de entrega el viernes.
- Si piden un **formato específico** para el reporte (fuente, extensión, estilo de citas).
- La **política de uso de IA** de la materia. Revisarla antes de usar IA para redactar el reporte.
- El **dataset**: todavía no está elegido (Bruno propone opciones, se decide el domingo 29 nov).

Roberto revisa la rúbrica en Canvas y actualiza este archivo con lo que encuentre.

## Cómo está organizado el repo
| Archivo o carpeta | Qué es |
|---|---|
| `README.md` | Cómo empezar |
| `CONTEXTO.md` | Este archivo: todo el contexto del proyecto |
| `DIVISION.md` | Reparto de tareas, contrato entre módulos, fechas |
| `CLAUDE.md` / `AGENTS.md` | Reglas para las IAs que usemos |
| `instrucciones/<nombre>.md` | Tarea detallada y prompt de cada persona |
| `src/` | El programa |
| `data/` | Los CSV |
| `reporte/` | Notas y borradores para el reporte |

## Para las IAs
Lee primero `CLAUDE.md`, luego este archivo, `DIVISION.md` y el archivo de la persona con la que trabajas. Si algo de la rúbrica no está claro, pregunta al estudiante en lugar de suponerlo.
