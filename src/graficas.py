# graficas.py  (dueño: Nico)
# Submenú de GRÁFICAS con matplotlib. Cada gráfica se guarda en salidas/graficas/.
#
# CONTRATO: menu_graficas(encabezados, matriz, tipos)

import os

import matplotlib.pyplot as plt

import datos
from utils import titulo, pausar, pedir_opcion, elegir_columna

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "salidas", "graficas")


def guardar_y_mostrar(nombre):
    """Guarda la figura actual como PNG, intenta mostrarla y la cierra."""
    os.makedirs(CARPETA, exist_ok=True)
    ruta = os.path.join(CARPETA, nombre + ".png")
    plt.tight_layout()
    plt.savefig(ruta)
    print("Gráfica guardada en:", os.path.abspath(ruta))
    try:
        plt.show()
    except Exception:
        pass
    plt.close()


def resumir_por_categoria(matriz, ind_texto, ind_num, tipo):
    """Regresa (categorías, valores) con suma, promedio o conteo por categoría."""
    grupos = datos.agrupar(matriz, ind_texto, ind_num)
    categorias = []
    valores = []
    for categoria in grupos:
        total = 0
        for x in grupos[categoria]:
            total = total + x
        if tipo == 1:
            valor = total
        elif tipo == 2:
            valor = total / len(grupos[categoria])
        else:
            valor = len(grupos[categoria])
        categorias.append(str(categoria))
        valores.append(valor)
    return categorias, valores


def grafica_barras(encabezados, matriz, numericas, textos):
    """Barras: suma, promedio o conteo de una columna numérica por categoría."""
    ind_texto = elegir_columna(encabezados, textos, "Columna de categoría: ")
    ind_num = elegir_columna(encabezados, numericas, "Columna numérica: ")
    print("  1 - Suma\n  2 - Promedio\n  3 - Conteo")
    tipo = pedir_opcion("¿Qué graficar? ", 1, 3)
    nombres_tipo = ("Suma", "Promedio", "Conteo")
    categorias, valores = resumir_por_categoria(matriz, ind_texto, ind_num, tipo)
    plt.figure(figsize=(9, 5))
    plt.bar(categorias, valores, color="steelblue")
    plt.title(nombres_tipo[tipo - 1] + " de " + encabezados[ind_num] + " por " + encabezados[ind_texto])
    plt.xlabel(encabezados[ind_texto])
    plt.ylabel(nombres_tipo[tipo - 1] + " de " + encabezados[ind_num])
    plt.xticks(rotation=45, ha="right")
    guardar_y_mostrar("barras_" + encabezados[ind_texto] + "_" + encabezados[ind_num])


def grafica_linea(encabezados, matriz, numericas):
    """Línea: valores de una columna numérica en el orden de las filas."""
    indice = elegir_columna(encabezados, numericas, "Columna a graficar: ")
    valores = datos.obtener_columna(matriz, indice)
    posiciones = []
    for i in range(len(valores)):
        posiciones.append(i + 1)
    plt.figure(figsize=(9, 5))
    plt.plot(posiciones, valores, marker="o", markersize=3, label=encabezados[indice])
    plt.title(encabezados[indice] + " a lo largo de los registros")
    plt.xlabel("Número de registro")
    plt.ylabel(encabezados[indice])
    plt.legend()
    plt.grid(True, alpha=0.3)
    guardar_y_mostrar("linea_" + encabezados[indice])


def grafica_dispersion(encabezados, matriz, numericas):
    """Dispersión: relación entre dos columnas numéricas."""
    a = elegir_columna(encabezados, numericas, "Columna eje X: ")
    b = elegir_columna(encabezados, numericas, "Columna eje Y: ")
    xs = []
    ys = []
    for fila in matriz:
        if isinstance(fila[a], (int, float)) and isinstance(fila[b], (int, float)):
            xs.append(fila[a])
            ys.append(fila[b])
    plt.figure(figsize=(8, 6))
    plt.scatter(xs, ys, alpha=0.7, color="darkorange")
    plt.title(encabezados[b] + " vs " + encabezados[a])
    plt.xlabel(encabezados[a])
    plt.ylabel(encabezados[b])
    plt.grid(True, alpha=0.3)
    guardar_y_mostrar("dispersion_" + encabezados[a] + "_" + encabezados[b])


def grafica_histograma(encabezados, matriz, numericas):
    """Histograma: distribución de una columna numérica con N intervalos."""
    indice = elegir_columna(encabezados, numericas, "Columna: ")
    intervalos = pedir_opcion("¿Cuántos intervalos (2 a 50)? ", 2, 50)
    valores = datos.obtener_columna(matriz, indice)
    plt.figure(figsize=(8, 5))
    plt.hist(valores, bins=intervalos, color="seagreen", edgecolor="black")
    plt.title("Distribución de " + encabezados[indice])
    plt.xlabel(encabezados[indice])
    plt.ylabel("Frecuencia")
    guardar_y_mostrar("histograma_" + encabezados[indice])


def grafica_pastel(encabezados, matriz, textos):
    """Pastel: cuántos registros hay de cada categoría (máx 8, el resto en 'Otros')."""
    indice = elegir_columna(encabezados, textos, "Columna de categoría: ")
    conteo = datos.contar_valores(matriz, indice)
    pares = []
    for categoria in conteo:
        pares.append((conteo[categoria], str(categoria)))
    # ordenar de mayor a menor (selección)
    for i in range(len(pares)):
        pos = i
        for j in range(i + 1, len(pares)):
            if pares[j][0] > pares[pos][0]:
                pos = j
        temporal = pares[i]
        pares[i] = pares[pos]
        pares[pos] = temporal
    etiquetas = []
    valores = []
    otros = 0
    for i in range(len(pares)):
        if i < 8:
            valores.append(pares[i][0])
            etiquetas.append(pares[i][1])
        else:
            otros = otros + pares[i][0]
    if otros > 0:
        valores.append(otros)
        etiquetas.append("Otros")
    plt.figure(figsize=(7, 7))
    plt.pie(valores, labels=etiquetas, autopct="%1.1f%%", startangle=90)
    plt.title("Registros por " + encabezados[indice])
    guardar_y_mostrar("pastel_" + encabezados[indice])


def menu_graficas(encabezados, matriz, tipos):
    numericas = datos.columnas_numericas(tipos)
    textos = datos.columnas_texto(tipos)
    while True:
        titulo("GRÁFICAS")
        print("1 - Barras (por categoría)")
        print("2 - Línea")
        print("3 - Dispersión (dos columnas)")
        print("4 - Histograma")
        print("5 - Pastel (por categoría)")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 5)
        if opcion == 0:
            break
        necesita_num = opcion in (1, 2, 3, 4)
        necesita_texto = opcion in (1, 5)
        if necesita_num and len(numericas) == 0:
            print("Este archivo no tiene columnas numéricas.")
        elif necesita_texto and len(textos) == 0:
            print("Este archivo no tiene columnas de texto.")
        elif opcion == 1:
            grafica_barras(encabezados, matriz, numericas, textos)
        elif opcion == 2:
            grafica_linea(encabezados, matriz, numericas)
        elif opcion == 3:
            grafica_dispersion(encabezados, matriz, numericas)
        elif opcion == 4:
            grafica_histograma(encabezados, matriz, numericas)
        else:
            grafica_pastel(encabezados, matriz, textos)
        pausar()
