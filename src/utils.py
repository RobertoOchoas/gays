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
    """Muestra las opciones y devuelve la columna que eligió el usuario."""
    for numero in range(len(indices)):
        print(" ", numero + 1, "-", encabezados[indices[numero]])
    eleccion = pedir_opcion(mensaje, 1, len(indices))
    return indices[eleccion - 1]


def imprimir_tabla(encabezados, filas, maximo_filas=20):
    """Imprime hasta maximo_filas registros con sus encabezados."""
    mostrar = filas[:maximo_filas]
    anchos = []
    for columna in range(len(encabezados)):
        ancho = len(str(encabezados[columna]))
        for fila in mostrar:
            largo = len(str(fila[columna]))
            if largo > ancho:
                ancho = largo
        anchos.append(ancho)

    for numero, fila in enumerate([encabezados] + mostrar):
        linea = ""
        for columna in range(len(encabezados)):
            texto = str(fila[columna])
            linea += texto.ljust(anchos[columna] + 2)
        print(linea)
        if numero == 0:
            print("-" * len(linea))
    if len(filas) > maximo_filas:
        print("... y", len(filas) - maximo_filas, "filas más")
