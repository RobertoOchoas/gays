# reportes.py  (dueño: Isa)
# Submenú de REPORTES. Ver instrucciones/isa.md para la lista completa de lo que debe hacer.
#
# CONTRATO (no cambiar nombre ni parámetros):
#   menu_reportes(encabezados, matriz, tipos)
#       encabezados: tupla | matriz: lista de listas | tipos: lista de "num"/"texto"
#
# Puedes importar:  from utils import ...   y   import datos

from utils import titulo, pausar, pedir_opcion


def menu_reportes(encabezados, matriz, tipos):
    while True:
        titulo("REPORTES")
        print("1 - (pendiente) Reporte general")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 1)
        if opcion == 0:
            break
        print("Todavía no implementado (Isa).")
        pausar()
