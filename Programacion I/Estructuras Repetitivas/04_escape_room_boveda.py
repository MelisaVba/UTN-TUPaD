# Ejercicio 4  — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

nombre = input("Ingrese nombre del agente: ")

while not nombre.isalpha():
    print("Error: El nombre debe contener solo letras")
    nombre = input("Ingrese nombre del agente: ")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print()
    print(f"Agente: {nombre}")
    print("El estado actual de la mision es:")
    print(f"Energia disponible: {energia}")
    print(f"Tiempo restante: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Alarma activa: {'Sí' if alarma else 'No'}") #operador ternario 
    print()
    print("\nQue desea hacer?")
    print("1) Forzar cerradura (-20 energía / -2 tiempo)")
    print("2) Hackear panel (-10 energía / -3 tiempo)")
    print("3) Descansar (+15 energía / -1 tiempo)")

    opcion = input("Seleccione una opcion: ")

    while not opcion.isdigit():
        print("Debe ingresar el numero de alguna de las opciones")
        opcion = input("Seleccione una opcion: ")

    opcion = int(opcion)

    # valido menu ppal
    if opcion < 1 or opcion > 3:
        print("Opcion invalida. Debe elegir entre 1 y 3.")
        input("\nPresione Enter para continuar...")
        continue

    # Forzar cerradura
    if opcion == 1: #cerradura
        energia -= 20
        tiempo -= 2
        racha_forzar += 1
        print("\nIntentando forzar cerradura...")

        if racha_forzar == 3: #span
            alarma = True
            print("Alarma activada. La cerradura se trabo!")# mejor se bloqueo
            input("\nPresione Enter para continuar...") 
            continue 

        if energia < 40:
            riesgo = input("Riesgo de alarma por energia baja. Elija un numero del 1 al 3: ") # juego de op

            while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                print("Error. Debe elegir un numero del 1 al 3")
                riesgo = input("Riesgo de alarma por energia baja. Elija un numero del 1 al 3: ")

            if riesgo == "3":
                alarma = True
                print("Activaste la alarma!")

        if not alarma:
            cerraduras_abiertas += 1
            print("Cerradura abierta!")
        else:
            print("No se pudo abrir la cerradura")
        
        input("\nPresione Enter para continuar...")

    # Hackear panel 
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0
        print("\nIniciando hackeo...")

        for i in range(4):
            print(f"Hackeando... paso {i+1}/4") # mejor
            #print("Paso", i, "completado.") 
            #print("Hackeo completado")
            codigo_parcial += "A"
        print("Hackeo finalizado")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Cerradura abierta")  

        input("\nPresione Enter para continuar...")

    # Descansar 
    elif opcion == 3:
        print("\nDescansando...")

        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("La alarma consume energia extra (-10)")

        print(f"Energia actual: {energia}")
        print(f"Tiempo restante: {tiempo}")

        input("\nPresione Enter para continuar...")
        
    # Bloqueo
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado")
        break

# 
if cerraduras_abiertas == 3:
    print(f"\nVICTORIA, agente {nombre}! La boveda fue abierta")
elif energia <= 0 or tiempo <= 0:
    print(f"\nDERROTA, agente {nombre}. Te quedaste sin recursos")