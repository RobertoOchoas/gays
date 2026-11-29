"""Compara los goles por partido entre las dos temporadas de La Liga."""

import os

import matplotlib.pyplot as plt

from datos import cargar_csv
from utils import imprimir_tabla, pedir_opcion


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVOS = ("laliga_2022_2023.csv", "laliga_2023_2024.csv")
TEMPORADAS = ("2022-2023", "2023-2024")


def construir_tabla(encabezados, matriz, minimo):
    """Cuenta cada marcador total y resume los partidos que alcanzan el mínimo."""
    indice_temporada = encabezados.index("temporada")
    indice_goles = encabezados.index("goles_totales")
    frecuencias = [{}, {}]
    maximo = 0
    for fila in matriz:
        temporada = fila[indice_temporada]
        goles = fila[indice_goles]
        if temporada in TEMPORADAS and isinstance(goles, int) and goles >= 0:
            grupo = frecuencias[TEMPORADAS.index(temporada)]
            grupo[goles] = grupo.get(goles, 0) + 1
            if goles > maximo:
                maximo = goles

    tabla = []
    resumen = []
    for goles in range(maximo + 1):
        tabla.append([goles, frecuencias[0].get(goles, 0), frecuencias[1].get(goles, 0)])
    for indice in range(len(TEMPORADAS)):
        partidos = 0
        superan = 0
        for goles, cantidad in frecuencias[indice].items():
            partidos += cantidad
            if goles >= minimo:
                superan += cantidad
        if partidos == 0:
            raise ValueError("Faltan partidos válidos de " + TEMPORADAS[indice])
        resumen.append([TEMPORADAS[indice], partidos, superan, 100 * superan / partidos])
    return tabla, resumen


def guardar_graficas(tabla, resumen, minimo, carpeta):
    """Guarda la distribución y la comparación por umbral en dos PNG."""
    os.makedirs(carpeta, exist_ok=True)
    goles = []
    primera = []
    segunda = []
    for fila in tabla:
        goles.append(fila[0])
        primera.append(fila[1])
        segunda.append(fila[2])

    figura, eje = plt.subplots(figsize=(8, 4))
    eje.plot(goles, primera, marker="o", label=TEMPORADAS[0])
    eje.plot(goles, segunda, marker="s", label=TEMPORADAS[1])
    eje.set(title="Distribución de goles por partido", xlabel="Goles totales", ylabel="Partidos")
    eje.set_xticks(goles)
    eje.legend()
    figura.tight_layout()
    figura.savefig(os.path.join(carpeta, "nico_distribucion_2022_2024.png"), dpi=150)
    plt.close(figura)

    figura, eje = plt.subplots(figsize=(7, 4))
    porcentajes = [resumen[0][3], resumen[1][3]]
    barras = eje.bar(TEMPORADAS, porcentajes, color=["#1565a5", "#bd5724"])
    eje.set(title="Partidos con al menos " + str(minimo) + " goles",
            xlabel="Temporada", ylabel="Porcentaje de partidos")
    eje.set_ylim(0, 110)
    for barra, porcentaje in zip(barras, porcentajes):
        eje.text(barra.get_x() + barra.get_width() / 2, porcentaje + 2,
                 f"{porcentaje:.2f}%", ha="center")
    figura.tight_layout()
    figura.savefig(os.path.join(carpeta, f"nico_minimo_{minimo}_goles_2022_2024.png"), dpi=150)
    plt.close(figura)


def menu_analisis_nico(encabezados, matriz):
    """Ejecuta la opción configurable con las dos temporadas en una matriz."""
    minimo = pedir_opcion("Mínimo de goles por partido (0 a 20): ", 0, 20)
    try:
        tabla, resumen = construir_tabla(encabezados, matriz, minimo)
    except ValueError as error:
        print("No se pudo comparar las temporadas:", error)
        return None

    print("\nPartidos por cantidad de goles")
    imprimir_tabla(("Goles", *TEMPORADAS), tabla, len(tabla))
    print("\nResumen de partidos que alcanzaron el mínimo")
    filas = []
    for temporada, partidos, alcanzan, porcentaje in resumen:
        filas.append([temporada, partidos, alcanzan, f"{porcentaje:.2f}%"])
    imprimir_tabla(("Temporada", "Partidos", "Alcanzan", "Porcentaje"), filas)

    primera, segunda = resumen
    diferencia = segunda[3] - primera[3]
    hallazgo = (
        f"Con un mínimo de {minimo} goles, {primera[2]} de {primera[1]} partidos "
        f"({primera[3]:.2f}%) alcanzaron el umbral en {primera[0]} y "
        f"{segunda[2]} de {segunda[1]} ({segunda[3]:.2f}%) en {segunda[0]}. "
        f"El cambio entre temporadas fue de {diferencia:+.2f} puntos porcentuales."
    )
    print(hallazgo)
    carpeta = os.path.join(RAIZ, "salidas", "graficas")
    guardar_graficas(tabla, resumen, minimo, carpeta)
    print("Gráficas guardadas en", carpeta)
    return hallazgo


def main():
    """Abre ambos CSV para probar la aportación individual desde la terminal."""
    try:
        encabezados, primera = cargar_csv(os.path.join(RAIZ, "data", ARCHIVOS[0]))
        encabezados_segunda, segunda = cargar_csv(os.path.join(RAIZ, "data", ARCHIVOS[1]))
    except (OSError, IndexError) as error:
        print("No se pudieron abrir los CSV de La Liga:", error)
        return
    if encabezados != encabezados_segunda:
        print("Las temporadas tienen encabezados distintos.")
        return
    menu_analisis_nico(encabezados, primera + segunda)


if __name__ == "__main__":
    main()
