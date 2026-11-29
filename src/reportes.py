# reportes.py  (dueño: Isa)
# Submenú de REPORTES: general, top N, filtros, por categoría y exportar.
#
# CONTRATO: menu_reportes(encabezados, matriz, tipos)

import os

import datos
from utils import titulo, pausar, pedir_opcion, pedir_texto, elegir_columna, imprimir_tabla

CARPETA_SALIDAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "salidas")


def minimo_maximo(lista):
    """Regresa una tupla (mínimo, máximo) de una lista de números."""
    menor = lista[0]
    mayor = lista[0]
    for x in lista:
        if x < menor:
            menor = x
        if x > mayor:
            mayor = x
    return (menor, mayor)


def ordenar_pares(pares, descendente):
    """Ordena una lista de tuplas (valor, fila) por el valor (burbuja)."""
    copia = []
    for p in pares:
        copia.append(p)
    n = len(copia)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if descendente:
                cambiar = copia[j][0] < copia[j + 1][0]
            else:
                cambiar = copia[j][0] > copia[j + 1][0]
            if cambiar:
                temporal = copia[j]
                copia[j] = copia[j + 1]
                copia[j + 1] = temporal
    return copia


def reporte_general(encabezados, matriz, tipos):
    """Opción 1: filas, columnas, tipos y rango (min, max) de cada numérica."""
    filas = []
    for i in range(len(encabezados)):
        if tipos[i] == "num":
            lista = datos.obtener_columna(matriz, i)
            rango = minimo_maximo(lista) if len(lista) > 0 else ("-", "-")
        else:
            rango = ("-", "-")
        filas.append([encabezados[i], tipos[i], rango[0], rango[1]])
    print("Filas:", len(matriz), "| Columnas:", len(encabezados))
    columnas = ("Columna", "Tipo", "Mínimo", "Máximo")
    imprimir_tabla(columnas, filas, 50)
    return columnas, filas


def top_n(encabezados, matriz, numericas):
    """Opción 2: los N registros con mayor o menor valor en una columna."""
    indice = elegir_columna(encabezados, numericas, "Columna para ordenar: ")
    n = pedir_opcion("¿Cuántos registros (N)? ", 1, len(matriz))
    print("  1 - Mayores\n  2 - Menores")
    orden = pedir_opcion("Elige: ", 1, 2)
    pares = []
    for fila in matriz:
        if isinstance(fila[indice], (int, float)):
            pares.append((fila[indice], fila))
    ordenados = ordenar_pares(pares, orden == 1)
    filas = []
    for par in ordenados[:n]:
        filas.append(par[1])
    imprimir_tabla(encabezados, filas, n)
    return encabezados, filas


def filtrar(encabezados, matriz, textos, numericas):
    """Opción 3: filtrar por un valor de texto o por un número mayor/menor."""
    print("  1 - Por categoría (texto)\n  2 - Por número (mayor / menor que)")
    tipo = pedir_opcion("Elige: ", 1, 2)
    if tipo == 1:
        if len(textos) == 0:
            print("No hay columnas de texto.")
            return None
        indice = elegir_columna(encabezados, textos, "Columna: ")
        valores = datos.valores_unicos(matriz, indice)
        for i in range(len(valores)):
            print(" ", i + 1, "-", valores[i])
        elegido = valores[pedir_opcion("Valor: ", 1, len(valores)) - 1]
        filas = datos.filtrar_filas(matriz, indice, elegido)
    else:
        if len(numericas) == 0:
            print("No hay columnas numéricas.")
            return None
        indice = elegir_columna(encabezados, numericas, "Columna: ")
        while True:
            try:
                limite = float(pedir_texto("Número límite: "))
                break
            except ValueError:
                print("Escribe un número.")
        print("  1 - Mayores que", limite, "\n  2 - Menores que", limite)
        signo = pedir_opcion("Elige: ", 1, 2)
        filas = []
        for fila in matriz:
            valor = fila[indice]
            if isinstance(valor, (int, float)):
                if (signo == 1 and valor > limite) or (signo == 2 and valor < limite):
                    filas.append(fila)
    print("\nSe encontraron", len(filas), "filas.")
    imprimir_tabla(encabezados, filas)
    return encabezados, filas


def por_categoria(encabezados, matriz, textos, numericas):
    """Opción 4: matriz resumen [categoría, cantidad, suma, promedio]."""
    ind_texto = elegir_columna(encabezados, textos, "Columna de categoría: ")
    ind_num = elegir_columna(encabezados, numericas, "Columna numérica: ")
    grupos = datos.agrupar(matriz, ind_texto, ind_num)
    resumen = []
    for categoria in grupos:
        cantidad = 0
        total = 0
        for x in grupos[categoria]:
            cantidad = cantidad + 1
            total = total + x
        resumen.append([categoria, cantidad, round(total, 2), round(total / cantidad, 2)])
    columnas = (encabezados[ind_texto], "Cantidad", "Suma " + encabezados[ind_num], "Promedio")
    imprimir_tabla(columnas, resumen, 50)
    return columnas, resumen


def exportar(ultimo):
    """Opción 5: guarda el último reporte en salidas/reporte_N.csv."""
    if ultimo is None:
        print("Primero genera un reporte.")
        return
    os.makedirs(CARPETA_SALIDAS, exist_ok=True)
    nombre = pedir_texto("Nombre del archivo (sin extensión): ")
    ruta = os.path.join(CARPETA_SALIDAS, nombre + ".csv")
    columnas, filas = ultimo
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(",".join(str(c) for c in columnas) + "\n")
        for fila in filas:
            textos = []
            for celda in fila:
                textos.append(str(celda))
            archivo.write(",".join(textos) + "\n")
    print("Reporte guardado en:", os.path.abspath(ruta))


def menu_reportes(encabezados, matriz, tipos):
    numericas = datos.columnas_numericas(tipos)
    textos = datos.columnas_texto(tipos)
    ultimo = None
    while True:
        titulo("REPORTES")
        print("1 - Reporte general del archivo")
        print("2 - Top N (mayores o menores)")
        print("3 - Filtrar registros")
        print("4 - Reporte por categoría")
        print("5 - Exportar el último reporte a CSV")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 5)
        if opcion == 0:
            break
        elif opcion == 1:
            ultimo = reporte_general(encabezados, matriz, tipos)
        elif opcion == 5:
            exportar(ultimo)
        elif len(numericas) == 0:
            print("Este archivo no tiene columnas numéricas.")
        elif opcion == 2:
            ultimo = top_n(encabezados, matriz, numericas)
        elif opcion == 3:
            resultado = filtrar(encabezados, matriz, textos, numericas)
            if resultado is not None:
                ultimo = resultado
        elif len(textos) == 0:
            print("Este archivo no tiene columnas de texto.")
        else:
            ultimo = por_categoria(encabezados, matriz, textos, numericas)
        pausar()
