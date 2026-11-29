# utils.py  (dueño: Roberto)
# Funciones de apoyo que usan TODOS los módulos. No cambiar nombres ni parámetros.


def titulo(texto):
    """Imprime un título con líneas."""
    print()
    print("=" * 50)
    print(texto)
    print("=" * 50)


def pausar():
    """Espera a que el usuario presione Enter."""
    input("\nPresiona Enter para continuar...")


def pedir_opcion(mensaje, minimo, maximo):
    """Pide un número entero entre minimo y maximo (incluidos). No truena si escriben letras."""
    while True:
        texto = input(mensaje)
        try:
            numero = int(texto)
        except ValueError:
            print("Escribe un número entero.")
            continue
        if numero >= minimo and numero <= maximo:
            return numero
        print("Elige un número entre", minimo, "y", maximo)


def pedir_texto(mensaje):
    """Pide un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("No puede estar vacío.")


def elegir_columna(encabezados, indices, mensaje):
    """
    Muestra las columnas cuyos índices están en la lista 'indices' y
    regresa el índice REAL (posición en encabezados) de la que elija el usuario.
    Ejemplo: elegir_columna(encabezados, columnas_numericas(tipos), "Columna: ")
    """
    for numero in range(len(indices)):
        print(" ", numero + 1, "-", encabezados[indices[numero]])
    eleccion = pedir_opcion(mensaje, 1, len(indices))
    return indices[eleccion - 1]


def imprimir_tabla(encabezados, filas, maximo_filas=20):
    """
    Imprime una tabla alineada.
    encabezados: tupla o lista de nombres. filas: lista de listas.
    Solo muestra las primeras 'maximo_filas' filas.
    """
    anchos = []
    for i in range(len(encabezados)):
        anchos.append(len(str(encabezados[i])))
    mostrar = filas[:maximo_filas]
    for fila in mostrar:
        for i in range(len(fila)):
            if len(str(fila[i])) > anchos[i]:
                anchos[i] = len(str(fila[i]))
    linea = ""
    for i in range(len(encabezados)):
        linea = linea + str(encabezados[i]).ljust(anchos[i] + 2)
    print(linea)
    print("-" * len(linea))
    for fila in mostrar:
        linea = ""
        for i in range(len(fila)):
            linea = linea + str(fila[i]).ljust(anchos[i] + 2)
        print(linea)
    if len(filas) > maximo_filas:
        print("... y", len(filas) - maximo_filas, "filas más")
