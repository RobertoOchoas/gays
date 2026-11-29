# estadisticas.py  (dueño: Evan)
# Submenú de ESTADÍSTICAS. Ver instrucciones/evan.md para la lista completa de lo que debe hacer.
#
# CONTRATO (no cambiar nombre ni parámetros):
#   menu_estadisticas(encabezados, matriz, tipos)
#       encabezados: tupla | matriz: lista de listas | tipos: lista de "num"/"texto"
#
# Puedes importar:  from utils import ...   y   import datos

from utils import titulo, pausar, pedir_opcion


def menu_estadisticas(encabezados, matriz, tipos):
    while True:
        titulo("ESTADÍSTICAS")
        print("1 - (pendiente) Estadísticas de una columna numérica")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 1)
        if opcion == 0:
            break
        print("Todavía no implementado (Evan).")
        pausar()
