import os

import datos
import estadisticas
import reportes
import graficas
from utils import titulo, pausar, pedir_opcion, pedir_texto, imprimir_tabla

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_INICIAL = os.path.join(CARPETA, "..", "data", "laliga_2022_2023.csv")


def cargar_archivo(ruta):
    """Carga un CSV y regresa (encabezados, matriz, tipos) o None si falla."""
    try:
        encabezados, matriz = datos.cargar_csv(ruta)
    except FileNotFoundError:
        print("No se encontró el archivo:", ruta)
        return None
    except (OSError, IndexError):
        print("No se pudo leer el archivo. ¿Es un CSV válido?")
        return None
    if not matriz:
        print("El archivo tiene encabezados pero no hay filas para analizar.")
        return None
    tipos = datos.detectar_tipos(matriz)
    return encabezados, matriz, tipos


def ver_info(encabezados, matriz, tipos):
    titulo("INFORMACIÓN DEL DATASET")
    print("Filas:", len(matriz), "| Columnas:", len(encabezados))
    for i in range(len(encabezados)):
        print(" -", encabezados[i], "(" + tipos[i] + ")")
    print()
    imprimir_tabla(encabezados, matriz, 5)


def guardar_hallazgo(ruta_csv, encabezados, matriz, tipos):
    """Guarda una medida elegida y la interpretación de quien la consultó."""
    numericas = datos.columnas_numericas(tipos)
    if not numericas:
        print("El archivo no tiene columnas numéricas.")
        return
    resultado = estadisticas.una_estadistica(encabezados, matriz, numericas)
    comentario = pedir_texto("¿Qué observaste en este resultado? ")
    carpeta = os.path.join(CARPETA, "..", "salidas")
    ruta = os.path.join(carpeta, "conclusiones.txt")
    try:
        os.makedirs(carpeta, exist_ok=True)
        with open(ruta, "a", encoding="utf-8") as archivo:
            archivo.write(os.path.basename(ruta_csv) + " | " + resultado + "\n")
            archivo.write(comentario + "\n\n")
    except OSError:
        print("No se pudo guardar el hallazgo.")
        return
    print("Hallazgo guardado en", os.path.abspath(ruta))


def main():
    ruta_actual = RUTA_INICIAL
    resultado = cargar_archivo(ruta_actual)
    if resultado is None:
        print("Programa terminado: no hay datos.")
        return
    encabezados, matriz, tipos = resultado

    while True:
        titulo("MENÚ PRINCIPAL")
        print("CSV actual:", os.path.basename(ruta_actual))
        print("1 - Estadísticas")
        print("2 - Reportes")
        print("3 - Gráficas")
        print("4 - Ver información del dataset")
        print("5 - Cargar otro archivo CSV")
        print("6 - Guardar un hallazgo en TXT")
        print("0 - Salir")
        opcion = pedir_opcion("Elige una opción: ", 0, 6)

        if opcion == 1:
            estadisticas.menu_estadisticas(encabezados, matriz, tipos)
        elif opcion == 2:
            reportes.menu_reportes(encabezados, matriz, tipos)
        elif opcion == 3:
            graficas.menu_graficas(encabezados, matriz, tipos)
        elif opcion == 4:
            ver_info(encabezados, matriz, tipos)
            pausar()
        elif opcion == 5:
            ruta = pedir_texto("Ruta del CSV: ")
            nuevo = cargar_archivo(ruta)
            if nuevo is not None:
                encabezados, matriz, tipos = nuevo
                ruta_actual = ruta
                print("Archivo cargado.")
        elif opcion == 6:
            guardar_hallazgo(ruta_actual, encabezados, matriz, tipos)
        else:
            print("¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
