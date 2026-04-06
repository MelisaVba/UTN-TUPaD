# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese nombre del operador: ")

while operador.isalpha() == False: # while not operador.isalpha(): (otra op)
    print("Entrada invalida. Ingrese solo letras")
    operador = input("Ingrese nombre del operador: ")

salir = False

while salir == False:
    print("\n")
    print("Seleccione una opcion")
    print("1. Reservar turno") 
    print("2. Cancelar turno") 
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    print("\n")
    opcion = input("Opción: ")

    # Validacion de opciones
    while opcion.isdigit() == False:
        print("Entrada invalida. Ingrese una opcion del 1 al 5")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    # reservar
    if opcion == 1:
        print("\nReservar turno")
        print("1. Lunes")
        print("2. Martes")

        dia = input("Seleccione dia: ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Entrada invalida. Ingrese 1 o 2")
            dia = input("Seleccione dia: ")

        nombre = input("Nombre paciente: ")

        while nombre.isalpha() == False:
            print("Entrada invalida. Ingrese letras")
            nombre = input("Nombre paciente: ")

        if dia == "1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente ya registrado")
            elif lunes1 == "":
                lunes1 = nombre
                print(f"1° Turno reservado para {nombre}")
            elif lunes2 == "":
                lunes2 = nombre
                print(f"2° Turno reservado para {nombre}")
            elif lunes3 == "":
                lunes3 = nombre
                print(f"3° Turno reservado para {nombre}")
            elif lunes4 == "":
                lunes4 = nombre
                print(f"4° Turno reservado para {nombre}")
            else:
                print("No hay turnos disponibles para el dia Lunes")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Paciente ya registrado")
            elif martes1 == "":
                martes1 = nombre
                print(f"1° Turno reservado para {nombre}")
            elif martes2 == "":
                martes2 = nombre
                print(f"2° Turno reservado para {nombre}")
            elif martes3 == "":
                martes3 = nombre
                print(f"3° Turno reservado para {nombre}")
            else:
                print("No hay turnos disponibles para el dia Martes")

        input("\nPresione Enter para continuar...")

    # cancelar
    elif opcion == 2:
        print("\nCancelar turno")
        print("1. Lunes")
        print("2. Martes")

        dia = input("Seleccione dia: ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Entrada inválida. Ingrese 1 o 2")
            dia = input("Seleccione dia: ")

        nombre = input("Nombre paciente: ")

        while nombre.isalpha() == False:
            print("Entrada invalida")
            nombre = input("Nombre paciente: ")

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                print("Turno cancelado")
            elif lunes2 == nombre:
                lunes2 = ""
                print("Turno cancelado")
            elif lunes3 == nombre:
                lunes3 = ""
                print("Turno cancelado")
            elif lunes4 == nombre:
                lunes4 = ""
                print("Turno cancelado")
            else:
                print("Paciente no encontrado")

        else:
            if martes1 == nombre:
                martes1 = ""
                print("Turno cancelado")
            elif martes2 == nombre:
                martes2 = ""
                print("Turno cancelado")
            elif martes3 == nombre:
                martes3 = ""
                print("Turno cancelado")
            else:
                print("Paciente no encontrado")

        input("\nPresione Enter para continuar...")

    # ver agenda del dia
    elif opcion == 3:
        print("\nAgenda del dia")
        print("1. Lunes")
        print("2. Martes")

        dia = input("Seleccione dia: ")

        while dia.isdigit() == False or (dia != "1" and dia != "2"):
            print("Entrada invalida. Ingrese 1 o 2")
            dia = input("Seleccione dia: ")

        if dia == "1":
            print("\nAgenda Lunes:")
            print("1:", lunes1 if lunes1 != "" else "(libre)")
            print("2:", lunes2 if lunes2 != "" else "(libre)")
            print("3:", lunes3 if lunes3 != "" else "(libre)")
            print("4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\nAgenda Martes:")
            print("1:", martes1 if martes1 != "" else "(libre)")
            print("2:", martes2 if martes2 != "" else "(libre)")
            print("3:", martes3 if martes3 != "" else "(libre)")

        input("\nPresione Enter para continuar...")

    # resumen general
    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        print("\nResumen:")
        print("Lunes → Ocupados:", ocupados_lunes, "| Libres:", 4 - ocupados_lunes) # mejor visual
        print("Martes → Ocupados:", ocupados_martes, "| Libres:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con mas turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Dia con mas turnos: Martes")
        else:
            print("Ambos dias tienen la misma cantidad de turnos agendados")

        input("\nPresione Enter para continuar...")

    # salir
    elif opcion == 5:
        print("Sistema cerrado")
        salir = True

    # 
    else:
        print("Error: opcion invalida. Ingrese un numero del 1 al 5")
        input("\nPresione Enter para continuar...")