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


def detectar_separador(primera_linea):
    """Regresa ';' si la primera línea tiene más ';' que ',', si no regresa ','."""
    if primera_linea.count(";") > primera_linea.count(","):
        return ";"
    return ","


def cargar_csv(ruta):
    """Lee un CSV y regresa (encabezados, matriz). Las filas incompletas se ignoran."""
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        primera = archivo.readline()
        separador = detectar_separador(primera)
        archivo.seek(0)
        lector = csv.reader(archivo, delimiter=separador)
        filas = []
        for fila in lector:
            if len(fila) > 0:
                filas.append(fila)
    if len(filas) == 0:
        raise IndexError("Archivo vacío")
    limpios = []
    for nombre in filas[0]:
        limpios.append(nombre.strip())
    encabezados = tuple(limpios)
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


def valores_unicos(matriz, indice):
    """Regresa la lista de valores sin repetir de una columna."""
    unicos = []
    for fila in matriz:
        if fila[indice] != "" and fila[indice] not in unicos:
            unicos.append(fila[indice])
    return unicos


def contar_valores(matriz, indice):
    """Regresa un diccionario {valor: cuántas veces aparece}."""
    conteo = {}
    for fila in matriz:
        valor = fila[indice]
        if valor != "":
            if valor in conteo:
                conteo[valor] = conteo[valor] + 1
            else:
                conteo[valor] = 1
    return conteo


def agrupar(matriz, indice_texto, indice_num):
    """Regresa un diccionario {categoría: lista de números de esa categoría}."""
    grupos = {}
    for fila in matriz:
        categoria = fila[indice_texto]
        valor = fila[indice_num]
        if categoria != "" and isinstance(valor, (int, float)):
            if categoria not in grupos:
                grupos[categoria] = []
            grupos[categoria].append(valor)
    return grupos


def filtrar_filas(matriz, indice, valor):
    """Regresa una nueva matriz solo con las filas donde fila[indice] == valor."""
    resultado = []
    for fila in matriz:
        if fila[indice] == valor:
            resultado.append(fila)
    return resultado
