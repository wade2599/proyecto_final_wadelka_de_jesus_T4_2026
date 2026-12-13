# ===== CineMax - Sistema de Reservas =====

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
FILAS = "ABCDE"   # 5 filas
COLUMNAS = 6      # 6 asientos por fila

cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

reservas = {}   # asientos de cada función
nombres = {}    # quién reservó cada asiento

def normalizar(texto):
    return texto.strip().lower().replace("á", "a").replace("é", "e")

def pedir_dia():
    entrada = input("Día (Lunes a Domingo): ")
    for dia in DIAS:
        if normalizar(dia) == normalizar(entrada):
            return dia
    print("Ese día no existe.")
    return None

def mostrar_cartelera(dia):
    print(f"\n--- Cartelera del {dia} ---")
    for f in cartelera[dia]:
        print(f"Sala {f['sala']} | {f['horario']} | {f['formato']} | {f['pelicula']}")

def limpiar_horario(horario):
    return horario.lower().replace(" ", "").replace(".", "")

def pedir_funcion():
    dia = pedir_dia()
    if dia is None:
        return None, None
    mostrar_cartelera(dia)
    sala = input("Sala (1-5): ").strip()
    horario = input("Horario (ej. 2:00 pm): ")
    for f in cartelera[dia]:
        if str(f["sala"]) == sala and limpiar_horario(f["horario"]) == limpiar_horario(horario):
            return dia, f
    print("No hay función en esa sala a ese horario.")
    return None, None 

def obtener_sala(dia, funcion):
    clave = (dia, funcion["sala"], funcion["horario"])
    if clave not in reservas:
        reservas[clave] = [["."] * COLUMNAS for fila in FILAS]
    return reservas[clave]

def mostrar_asientos(dia, funcion):
    sala = obtener_sala(dia, funcion)
    print(f"\n{funcion['pelicula']} ({funcion['formato']}) - {dia} {funcion['horario']}")
    print("    " + "  ".join(str(n) for n in range(1, COLUMNAS + 1)))
    for i, letra in enumerate(FILAS):
        print(letra + "   " + "  ".join(sala[i]))

def pedir_asiento():
    texto = input("Asiento (ej. C3): ").strip().upper()
    if len(texto) >= 2 and texto[0] in FILAS and texto[1:].isdecimal():
        columna = int(texto[1:]) - 1
        if 0 <= columna < COLUMNAS:
            return texto[0] + str(columna + 1), FILAS.index(texto[0]), columna
    print("Ese asiento no existe.")
    return None

def reservar():
    dia, funcion = pedir_funcion()
    if funcion is None:
        return
    mostrar_asientos(dia, funcion)
    asiento = pedir_asiento()
    if asiento is None:
        return
    codigo, fila, columna = asiento
    sala = obtener_sala(dia, funcion)
    if sala[fila][columna] == "X":
        print("Ese asiento ya está ocupado.")
        return
    nombre = input("Tu nombre: ").strip()
    if nombre == "":
        print("Debes escribir un nombre.")
        return
    sala[fila][columna] = "X"
    nombres[(dia, funcion["sala"], codigo)] = nombre
    print(f"Reserva lista: {nombre}, asiento {codigo}, {funcion['pelicula']} ({funcion['formato']})")

def cancelar():
    dia, funcion = pedir_funcion()
    if funcion is None:
        return
    mostrar_asientos(dia, funcion)
    asiento = pedir_asiento()
    if asiento is None:
        return
    codigo, fila, columna = asiento
    sala = obtener_sala(dia, funcion)
    if sala[fila][columna] == ".":
        print("Ese asiento no está reservado.")
        return
    sala[fila][columna] = "."
    nombres.pop((dia, funcion["sala"], codigo), None)
    print(f"Reserva del asiento {codigo} cancelada.")  


def ver_disponibilidad():
    dia = pedir_dia()
    if dia is None:
        return
    total = len(FILAS) * COLUMNAS
    print(f"\n--- Disponibilidad del {dia} ---")
    for f in cartelera[dia]:
        sala = obtener_sala(dia, f)
        ocupados = sum(fila.count("X") for fila in sala)
        porcentaje = ocupados / total * 100
        print(f"Sala {f['sala']} {f['horario']} | {f['pelicula']}: {total - ocupados} libres, {ocupados} ocupados ({porcentaje:.1f}%)")

def menu():
    while True:
        print("\n===== CineMax - Sistema de Reservas =====")
        print("1. Ver cartelera de un día")
        print("2. Mostrar asientos de una función")
        print("3. Reservar asiento")
        print("4. Cancelar reserva")
        print("5. Ver disponibilidad")
        print("6. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            dia = pedir_dia()
            if dia:
                mostrar_cartelera(dia)
        elif opcion == "2":
            dia, funcion = pedir_funcion()
            if funcion:
                mostrar_asientos(dia, funcion)
        elif opcion == "3":
            reservar()
        elif opcion == "4":
            cancelar()
        elif opcion == "5":
            ver_disponibilidad()
        elif opcion == "6":
            print("¡Gracias por usar CineMax!")
            break
        else:
            print("Opción no válida.")

menu()