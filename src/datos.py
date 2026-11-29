# datos.py  (dueño: Bruno)
# Lectura y preparación del CSV. Todos los demás módulos dependen de este.
#
# FORMATO QUE REGRESA (contrato, no cambiar):
#   encabezados -> TUPLA de nombres de columnas      ("id", "fecha", "precio", ...)
#   matriz      -> LISTA DE LISTAS, una lista por fila   [[1, "2026-01-05", 350], ...]
#   tipos       -> LISTA con "num" o "texto" por columna ["num", "texto", "num", ...]
#
# Esta es la versión v0 que dejó Roberto para que el programa corra desde el día 1.
# Bruno: léela completa, entiéndela y mejórala (ver instrucciones/bruno.md).

import csv


def convertir_valor(texto):
    """Convierte un texto a int o float si se puede; si no, lo deja como texto."""
    texto = texto.strip()
    try:
        return int(texto)
    except ValueError:
        pass
    try:
        return float(texto)
    except ValueError:
        return texto


def cargar_csv(ruta):
    """Lee un CSV y regresa (encabezados, matriz). Las filas incompletas se ignoran."""
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        lector = csv.reader(archivo)
        filas = list(lector)
    encabezados = tuple(filas[0])
    matriz = []
    for fila in filas[1:]:
        if len(fila) == len(encabezados):
            nueva = []
            for celda in fila:
                nueva.append(convertir_valor(celda))
            matriz.append(nueva)
    return encabezados, matriz


def detectar_tipos(matriz):
    """Regresa una lista con 'num' o 'texto' por columna (ignora celdas vacías)."""
    if len(matriz) == 0:
        return []
    tipos = []
    for col in range(len(matriz[0])):
        tipo = "num"
        for fila in matriz:
            valor = fila[col]
            if valor != "" and not isinstance(valor, (int, float)):
                tipo = "texto"
        tipos.append(tipo)
    return tipos


def columnas_numericas(tipos):
    """Regresa la lista de ÍNDICES de columnas numéricas."""
    indices = []
    for i in range(len(tipos)):
        if tipos[i] == "num":
            indices.append(i)
    return indices


def columnas_texto(tipos):
    """Regresa la lista de ÍNDICES de columnas de texto (categorías)."""
    indices = []
    for i in range(len(tipos)):
        if tipos[i] == "texto":
            indices.append(i)
    return indices


def obtener_columna(matriz, indice):
    """Regresa una lista con todos los valores de la columna 'indice' (sin vacíos)."""
    valores = []
    for fila in matriz:
        if fila[indice] != "":
            valores.append(fila[indice])
    return valores


def filtrar_filas(matriz, indice, valor):
    """Regresa una nueva matriz solo con las filas donde fila[indice] == valor."""
    resultado = []
    for fila in matriz:
        if fila[indice] == valor:
            resultado.append(fila)
    return resultado
