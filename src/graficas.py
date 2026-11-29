# graficas.py  (dueño: Nico)
# Submenú de GRÁFICAS con matplotlib. Ver instrucciones/nico.md para la lista completa.
#
# CONTRATO (no cambiar nombre ni parámetros):
#   menu_graficas(encabezados, matriz, tipos)
#       encabezados: tupla | matriz: lista de listas | tipos: lista de "num"/"texto"
#
# Puedes importar:  from utils import ...   y   import datos
# Las imágenes se guardan en la carpeta salidas/graficas/ (se crea sola; no se sube a git).

from utils import titulo, pausar, pedir_opcion


def menu_graficas(encabezados, matriz, tipos):
    while True:
        titulo("GRÁFICAS")
        print("1 - (pendiente) Gráfica de barras")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 1)
        if opcion == 0:
            break
        print("Todavía no implementado (Nico).")
        pausar()
