import os

import matplotlib.pyplot as plt

import datos
from estadisticas import correlacion
from utils import titulo, pausar, pedir_opcion

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVOS = (("2022-2023", os.path.join(CARPETA, "..", "data", "laliga_2022_2023.csv")),
            ("2023-2024", os.path.join(CARPETA, "..", "data", "laliga_2023_2024.csv")))
SALIDAS = os.path.join(CARPETA, "..", "salidas")


def cargar_temporadas():
    """Regresa una lista de tuplas (nombre_temporada, encabezados, matriz)."""
    temporadas = []
    for nombre, ruta in ARCHIVOS:
        encabezados, matriz = datos.cargar_csv(ruta)
        temporadas.append((nombre, encabezados, matriz))
    return temporadas


def col(encabezados, nombre):
    """Regresa la posición de la columna con ese nombre."""
    for i in range(len(encabezados)):
        if encabezados[i] == nombre:
            return i
    return -1


def promedio(lista):
    """Promedio de una lista de números."""
    if len(lista) == 0:
        return 0
    total = 0
    for x in lista:
        total = total + x
    return total / len(lista)


def guardar_grafica(nombre):
    """Guarda la gráfica actual en salidas/graficas/ y la cierra."""
    carpeta = os.path.join(SALIDAS, "graficas")
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, nombre + ".png")
    plt.tight_layout()
    plt.savefig(ruta)
    try:
        plt.show()
    except Exception:
        pass
    plt.close()
    print("Gráfica guardada en:", os.path.abspath(ruta))


def elegir_temporada(temporadas):
    """El usuario elige la temporada; regresa (nombre, encabezados, matriz)."""
    for i in range(len(temporadas)):
        print(" ", i + 1, "-", temporadas[i][0])
    opcion = pedir_opcion("Temporada: ", 1, len(temporadas))
    return temporadas[opcion - 1]


def analisis_roberto(temporada, graficar):
    """¿Se meten más goles de local o de visitante?"""
    nombre, enc, matriz = temporada
    locales = datos.obtener_columna(matriz, col(enc, "goles_local"))
    visitas = datos.obtener_columna(matriz, col(enc, "goles_visitante"))
    p_local = promedio(locales)
    p_visita = promedio(visitas)
    if p_visita == 0:
        return f"[Roberto] En {nombre} el promedio visitante fue cero. La diferencia porcentual no se puede calcular."
    diferencia = (p_local - p_visita) / p_visita * 100
    texto = ("[Roberto] En " + nombre + " los locales anotaron " + str(round(p_local, 2)) +
             " goles por partido y los visitantes " + str(round(p_visita, 2)) +
             ": el local mete " + str(round(diferencia, 1)) + "% más goles.")
    if graficar:
        plt.figure(figsize=(6, 5))
        plt.bar(["Local", "Visitante"], [p_local, p_visita], color=["steelblue", "darkorange"])
        plt.title("Goles promedio por partido, " + nombre)
        plt.ylabel("Goles por partido")
        guardar_grafica("roberto_local_vs_visita_" + nombre)
    return texto


def analisis_bruno(temporada, graficar):
    """¿Cuántos tiros se necesitan para meter un gol?"""
    nombre, enc, matriz = temporada
    columna_local = col(enc, "tiros_local")
    columna_visita = col(enc, "tiros_visitante")
    columna_goles = col(enc, "goles_totales")
    tiros = 0
    goles = 0
    for fila in matriz:
        tiros = tiros + fila[columna_local] + fila[columna_visita]
        goles = goles + fila[columna_goles]
    if goles == 0:
        return f"[Bruno] En {nombre} no hubo goles para calcular los tiros por gol."
    tiros_por_gol = tiros / goles
    texto = ("[Bruno] En " + nombre + " hubo " + str(tiros) + " tiros y " + str(goles) +
             " goles: se necesitaron " + str(round(tiros_por_gol, 2)) + " tiros por cada gol.")
    if graficar:
        plt.figure(figsize=(6, 5))
        plt.bar(["Tiros", "Goles"], [tiros, goles], color=["gray", "seagreen"])
        plt.title("Tiros contra goles, " + nombre)
        plt.ylabel("Total en la temporada")
        guardar_grafica("bruno_tiros_vs_goles_" + nombre)
    return texto


def analisis_evan(temporadas, graficar):
    """¿Qué temporada tuvo más goles por partido?"""
    nombres = []
    medias = []
    for nombre, enc, matriz in temporadas:
        nombres.append(nombre)
        medias.append(promedio(datos.obtener_columna(matriz, col(enc, "goles_totales"))))
    if medias[1] > medias[0]:
        cambio = "subió"
    elif medias[1] < medias[0]:
        cambio = "bajó"
    else:
        cambio = "se mantuvo"
    texto = ("[Evan] El promedio de goles por partido " + cambio + " de " + str(round(medias[0], 2)) +
             " (" + nombres[0] + ") a " + str(round(medias[1], 2)) + " (" + nombres[1] + ").")
    if graficar:
        plt.figure(figsize=(6, 5))
        plt.plot(nombres, medias, marker="o")
        plt.title("Goles promedio por partido por temporada")
        plt.xlabel("Temporada")
        plt.ylabel("Goles por partido")
        guardar_grafica("evan_goles_por_temporada")
    return texto


def analisis_isa(temporada, n, graficar):
    """¿Qué equipos ganan más partidos en casa? (top N)"""
    nombre, enc, matriz = temporada
    columna_equipo = col(enc, "local")
    columna_resultado = col(enc, "resultado")
    victorias = {}
    for fila in matriz:
        if fila[columna_resultado] == "Victoria local":
            equipo = fila[columna_equipo]
            if equipo in victorias:
                victorias[equipo] = victorias[equipo] + 1
            else:
                victorias[equipo] = 1
    pares = []
    for equipo in victorias:
        pares.append((victorias[equipo], equipo))
    for i in range(len(pares)):
        pos = i
        for j in range(i + 1, len(pares)):
            if pares[j][0] > pares[pos][0]:
                pos = j
        temporal = pares[i]
        pares[i] = pares[pos]
        pares[pos] = temporal
    top = pares[:n]
    nombres_top = []
    for cantidad, equipo in top:
        nombres_top.append(f"{equipo} ({cantidad})")
    lista_equipos = ", ".join(nombres_top)
    texto = f"[Isa] En {nombre} los {n} equipos con más victorias en casa fueron: {lista_equipos}."
    if graficar:
        etiquetas = []
        valores = []
        for par in top:
            etiquetas.append(par[1])
            valores.append(par[0])
        plt.figure(figsize=(8, 5))
        plt.bar(etiquetas, valores, color="purple")
        plt.title("Top " + str(n) + " victorias como local, " + nombre)
        plt.ylabel("Victorias en casa")
        plt.xticks(rotation=45, ha="right")
        guardar_grafica("isa_top_local_" + nombre)
    return texto


def analisis_nico(temporada, graficar):
    """¿Más tiros significa más goles? (correlación de Pearson)"""
    nombre, enc, matriz = temporada
    columna_tiros = col(enc, "tiros_local")
    columna_goles = col(enc, "goles_local")
    tiros = []
    goles = []
    for partido in matriz:
        tiros_local = partido[columna_tiros]
        goles_local = partido[columna_goles]
        if isinstance(tiros_local, (int, float)) and isinstance(goles_local, (int, float)):
            tiros.append(tiros_local)
            goles.append(goles_local)

    r = correlacion(tiros, goles)
    if r is None:
        return f"[Nico] En {nombre} los datos no permiten calcular la correlación."
    if abs(r) >= 0.5:
        fuerza = "fuerte"
    elif abs(r) >= 0.3:
        fuerza = "moderada"
    else:
        fuerza = "débil"
    texto = f"[Nico] En {nombre} la correlación entre tiros y goles del local es {r:.2f} (relación {fuerza})."
    if graficar:
        # DEMO: contar cuántos partidos tienen el mismo par (tiros, goles)
        veces = {}
        for i in range(len(tiros)):
            par = (tiros[i], goles[i])
            if par in veces:
                veces[par] = veces[par] + 1
            else:
                veces[par] = 1
        xs = []
        ys = []
        tamanos = []
        for par in veces:
            xs.append(par[0])
            ys.append(par[1])
            tamanos.append(veces[par] * 25)   # más partidos = punto más grande

        # DEMO: línea de tendencia (mínimos cuadrados, hecha a mano)
        n = len(tiros)
        mx = promedio(tiros)
        my = promedio(goles)
        arriba = 0
        abajo = 0
        for i in range(n):
            arriba = arriba + (tiros[i] - mx) * (goles[i] - my)
            abajo = abajo + (tiros[i] - mx) ** 2
        pendiente = arriba / abajo
        inicio = my - pendiente * mx
        x_min = minimo_lista(tiros)
        x_max = maximo_lista(tiros)

        plt.figure(figsize=(7, 5))
        plt.scatter(xs, ys, s=tamanos, alpha=0.5, label="Partidos (tamaño = cuántos se repiten)")
        plt.plot([x_min, x_max], [inicio + pendiente * x_min, inicio + pendiente * x_max],
                 color="red", label="Tendencia: +" + str(round(pendiente, 3)) + " goles por tiro")
        plt.title("Tiros vs goles del local, " + nombre + " (r = " + str(round(r, 2)) + ")")
        plt.xlabel("Tiros del local")
        plt.ylabel("Goles del local")
        plt.legend(loc="best", fontsize=8)
        guardar_grafica("nico_tiros_vs_goles_" + nombre)
    return texto


def minimo_lista(lista):
    """Número más chico de una lista."""
    menor = lista[0]
    for x in lista:
        if x < menor:
            menor = x
    return menor


def maximo_lista(lista):
    """Número más grande de una lista."""
    mayor = lista[0]
    for x in lista:
        if x > mayor:
            mayor = x
    return mayor


def escribir_conclusiones(temporadas):
    """Escribe salidas/conclusiones.txt con los hallazgos de las dos temporadas."""
    lineas = []
    for temporada in temporadas:
        lineas.append(analisis_roberto(temporada, False))
        lineas.append(analisis_bruno(temporada, False))
        lineas.append(analisis_isa(temporada, 3, False))
        lineas.append(analisis_nico(temporada, False))
    lineas.append(analisis_evan(temporadas, False))
    os.makedirs(SALIDAS, exist_ok=True)
    ruta = os.path.join(SALIDAS, "conclusiones.txt")
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write("CONCLUSIONES DEL ANÁLISIS DE LA LIGA (2022-2023 y 2023-2024)\n\n")
        for i in range(len(lineas)):
            archivo.write(str(i + 1) + ". " + lineas[i] + "\n")
    print(len(lineas), "conclusiones guardadas en:", os.path.abspath(ruta))


def menu_analisis():
    try:
        temporadas = cargar_temporadas()
    except (OSError, IndexError):
        print("No se encontraron los CSV de La Liga en la carpeta data/.")
        pausar()
        return
    while True:
        titulo("ANÁLISIS DEL EQUIPO (LA LIGA)")
        print("1 - Roberto: ¿se meten más goles de local o de visitante?")
        print("2 - Bruno: ¿cuántos tiros se necesitan por gol?")
        print("3 - Evan: ¿qué temporada tuvo más goles?")
        print("4 - Isa: ¿qué equipos ganan más en casa? (top N)")
        print("5 - Nico: ¿más tiros significa más goles?")
        print("6 - Guardar todas las conclusiones en un archivo .txt")
        print("0 - Volver")
        opcion = pedir_opcion("Elige una opción: ", 0, 6)
        if opcion == 0:
            break
        elif opcion == 3:
            print("\n" + analisis_evan(temporadas, True))
        elif opcion == 6:
            escribir_conclusiones(temporadas)
        else:
            temporada = elegir_temporada(temporadas)
            if opcion == 1:
                print("\n" + analisis_roberto(temporada, True))
            elif opcion == 2:
                print("\n" + analisis_bruno(temporada, True))
            elif opcion == 4:
                n = pedir_opcion("¿Cuántos equipos (1 a 20)? ", 1, 20)
                print("\n" + analisis_isa(temporada, n, True))
            else:
                print("\n" + analisis_nico(temporada, True))
        pausar()
