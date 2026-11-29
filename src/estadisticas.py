# estadisticas.py  (dueño: Evan)
# Submenú de ESTADÍSTICAS. Todo se calcula a mano con ciclos.
#
# CONTRATO: menu_estadisticas(encabezados, matriz, tipos)

import math

import datos
from utils import titulo, pausar, pedir_opcion, elegir_columna, imprimir_tabla

# Tupla con los nombres de las estadísticas disponibles (el usuario elige una)
NOMBRES = ("Suma", "Conteo", "Media", "Mediana", "Moda", "Mínimo",
           "Máximo", "Rango", "Varianza", "Desviación estándar")


def suma(lista):
    """Suma todos los números de la lista."""
    total = 0
    for x in lista:
        total = total + x
    return total


def conteo(lista):
    """Cuenta cuántos elementos tiene la lista."""
    n = 0
    for x in lista:
        n = n + 1
    return n


def media(lista):
    """Promedio de la lista (0 si está vacía)."""
    n = conteo(lista)
    if n == 0:
        return 0
    return suma(lista) / n


def ordenar(lista):
    """Regresa una copia ordenada de menor a mayor (ordenamiento por selección)."""
    copia = []
    for x in lista:
        copia.append(x)
    for i in range(len(copia)):
        pos_menor = i
        for j in range(i + 1, len(copia)):
            if copia[j] < copia[pos_menor]:
                pos_menor = j
        temporal = copia[i]
        copia[i] = copia[pos_menor]
        copia[pos_menor] = temporal
    return copia


def mediana(lista):
    """Valor central de la lista ordenada."""
    n = conteo(lista)
    if n == 0:
        return 0
    ordenada = ordenar(lista)
    mitad = n // 2
    if n % 2 == 1:
        return ordenada[mitad]
    return (ordenada[mitad - 1] + ordenada[mitad]) / 2


def moda(lista):
    """Valor(es) que más se repiten. Regresa una lista por si hay empate."""
    veces = {}
    for x in lista:
        if x in veces:
            veces[x] = veces[x] + 1
        else:
            veces[x] = 1
    mayor = 0
    for valor in veces:
        if veces[valor] > mayor:
            mayor = veces[valor]
    modas = []
    for valor in veces:
        if veces[valor] == mayor:
            modas.append(valor)
    return modas


def minimo(lista):
    """Número más chico de la lista."""
    if conteo(lista) == 0:
        return 0
    menor = lista[0]
    for x in lista:
        if x < menor:
            menor = x
    return menor


def maximo(lista):
    """Número más grande de la lista."""
    if conteo(lista) == 0:
        return 0
    mayor = lista[0]
    for x in lista:
        if x > mayor:
            mayor = x
    return mayor


def rango(lista):
    """Regresa una tupla (mínimo, máximo)."""
    return (minimo(lista), maximo(lista))


def varianza(lista):
    """Varianza poblacional: promedio de las distancias al cuadrado a la media."""
    n = conteo(lista)
    if n == 0:
        return 0
    m = media(lista)
    acumulado = 0
    for x in lista:
        acumulado = acumulado + (x - m) ** 2
    return acumulado / n


def desviacion_estandar(lista):
    """Raíz cuadrada de la varianza."""
    return math.sqrt(varianza(lista))


def correlacion(lista_x, lista_y):
    """Correlación de Pearson entre dos listas del mismo tamaño (-1 a 1)."""
    n = conteo(lista_x)
    if n == 0 or n != conteo(lista_y):
        return 0
    mx = media(lista_x)
    my = media(lista_y)
    arriba = 0
    suma_x = 0
    suma_y = 0
    for i in range(n):
        dx = lista_x[i] - mx
        dy = lista_y[i] - my
        arriba = arriba + dx * dy
        suma_x = suma_x + dx ** 2
        suma_y = suma_y + dy ** 2
    if suma_x == 0 or suma_y == 0:
        return 0
    return arriba / math.sqrt(suma_x * suma_y)


def calcular(numero, lista):
    """Calcula la estadística número 'numero' (1 a 10) según la tupla NOMBRES."""
    if numero == 1:
        return suma(lista)
    elif numero == 2:
        return conteo(lista)
    elif numero == 3:
        return media(lista)
    elif numero == 4:
        return mediana(lista)
    elif numero == 5:
        return moda(lista)
    elif numero == 6:
        return minimo(lista)
    elif numero == 7:
        return maximo(lista)
    elif numero == 8:
        return rango(lista)
    elif numero == 9:
        return varianza(lista)
    else:
        return desviacion_estandar(lista)


def formato(valor):
    """Redondea floats a 2 decimales para mostrarlos bonito."""
    if isinstance(valor, float):
        return round(valor, 2)
    if isinstance(valor, tuple):
        return (formato(valor[0]), formato(valor[1]))
    return valor


def una_estadistica(encabezados, matriz, numericas):
    """Opción 1: el usuario elige columna y estadística."""
    indice = elegir_columna(encabezados, numericas, "Elige la columna: ")
    print()
    for i in range(len(NOMBRES)):
        print(" ", i + 1, "-", NOMBRES[i])
    numero = pedir_opcion("¿Qué estadística quieres? ", 1, len(NOMBRES))
    lista = datos.obtener_columna(matriz, indice)
    resultado = calcular(numero, lista)
    print("\n" + NOMBRES[numero - 1], "de", encabezados[indice], "=", formato(resultado))


def resumen(encabezados, matriz, numericas):
    """Opción 2: todas las estadísticas de una columna."""
    indice = elegir_columna(encabezados, numericas, "Elige la columna: ")
    lista = datos.obtener_columna(matriz, indice)
    filas = []
    for i in range(len(NOMBRES)):
        filas.append([NOMBRES[i], formato(calcular(i + 1, lista))])
    print("\nResumen de", encabezados[indice])
    imprimir_tabla(("Estadística", "Valor"), filas)


def por_categoria(encabezados, matriz, numericas, textos):
    """Opción 3: media, suma o conteo de una columna numérica por categoría."""
    ind_texto = elegir_columna(encabezados, textos, "Columna de categoría: ")
    ind_num = elegir_columna(encabezados, numericas, "Columna numérica: ")
    print("  1 - Media\n  2 - Suma\n  3 - Conteo")
    tipo = pedir_opcion("¿Qué calcular? ", 1, 3)
    grupos = datos.agrupar(matriz, ind_texto, ind_num)
    filas = []
    for categoria in grupos:
        if tipo == 1:
            valor = media(grupos[categoria])
        elif tipo == 2:
            valor = suma(grupos[categoria])
        else:
            valor = conteo(grupos[categoria])
        filas.append([categoria, formato(valor)])
    imprimir_tabla((encabezados[ind_texto], encabezados[ind_num]), filas, 50)


def comparar(encabezados, matriz, numericas):
    """Opción 4: media de dos columnas y su correlación."""
    a = elegir_columna(encabezados, numericas, "Primera columna: ")
    b = elegir_columna(encabezados, numericas, "Segunda columna: ")
    lista_a = []
    lista_b = []
    for fila in matriz:
        if isinstance(fila[a], (int, float)) and isinstance(fila[b], (int, float)):
            lista_a.append(fila[a])
            lista_b.append(fila[b])
    print("\nMedia de", encabezados[a], "=", formato(media(lista_a)))
    print("Media de", encabezados[b], "=", formato(media(lista_b)))
    r = correlacion(lista_a, lista_b)
    print("Correlación =", formato(r))
    if r > 0.5:
        print("Relación positiva fuerte: cuando una sube, la otra también.")
    elif r < -0.5:
        print("Relación negativa fuerte: cuando una sube, la otra baja.")
    else:
        print("Relación débil o nula.")


def menu_estadisticas(encabezados, matriz, tipos):
    numericas = datos.columnas_numericas(tipos)
    textos = datos.columnas_texto(tipos)
    while True:
        titulo("ESTADÍSTICAS")
        print("1 - Elegir columna y estadística")
        print("2 - Resumen completo de una columna")
        print("3 - Estadística por categoría")
        print("4 - Comparar dos columnas (correlación)")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 4)
        if opcion == 0:
            break
        if len(numericas) == 0:
            print("Este archivo no tiene columnas numéricas.")
        elif opcion == 1:
            una_estadistica(encabezados, matriz, numericas)
        elif opcion == 2:
            resumen(encabezados, matriz, numericas)
        elif opcion == 3:
            if len(textos) == 0:
                print("Este archivo no tiene columnas de texto.")
            else:
                por_categoria(encabezados, matriz, numericas, textos)
        else:
            comparar(encabezados, matriz, numericas)
        pausar()
