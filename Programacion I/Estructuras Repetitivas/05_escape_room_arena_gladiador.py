# Ejercicio 5  — “Escape Room:"La Arena del Gladiador"

print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Ingrese el nombre del gladiador: ")

while not nombre.isalpha():
    print("Error: El nombre solo puede contener letras")
    nombre = input("Ingrese el nombre del gladiador: ")

# 2 - 
vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3
dani_base_ataquePesado = 15 #daño base jugador/gladiador
danio_base_enemigo = 12  

turno_gladiador = True #juego activo


print("=== INICIO DEL COMBATE === ")

# 3 - 
while vida_gladiador > 0 and vida_enemigo > 0:

    print(f"La vida de {nombre} es HD:{vida_gladiador}")
    print(f"La vida del enemigo es HD:{vida_enemigo}")
    print(f"Cantidad de pociones de vida disponibles {pociones_vida}")
    print("===========================")

    print("¿Que deseas hacer?")
    print("1. Ataque pesado")
    print("2. Ráfaga veloz")
    print("3. Curar")
    print()

    # valido menu ppal
    opcion = input("Seleccione una opcion: ")

    # esta op es mejor
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error. Debe ingresar un numero del 1 al 3")
        opcion = input("Seleccione una opcion: ")

    opcion = int(opcion)

    # while not opcion.isdigit(): # A
    #     print("Error. Debe ingresar un numero")
    #     opcion = input("Seleccione una opcion: ")

    # opcion = int(opcion)

    # while opcion < 1 or opcion > 3: # 9
    #     print("Error. Debe ingresar un numero del 1 al 3")
    #     opcion = input("Seleccione una opcion: ")

    #     while not opcion.isdigit(): # A
    #         print("Error. Debe ingresar un numero")
    #         opcion = input("Seleccione una opcion: ")

    #     opcion = int(opcion)


    # ataque pesado
    if opcion == 1:
        print("\nEjecutando ATAQUE PESADO...")

        if vida_enemigo < 20:
            danio = dani_base_ataquePesado * 1.5
            print("Golpe critico!")
        else:
            danio = dani_base_ataquePesado

        vida_enemigo -= danio
        if vida_enemigo < 0:
            vida_enemigo = 0

        print(f"Atacaste al enemigo por {danio} puntos de daño!")

    # rafaga veloz
    elif opcion == 2:
        print("\n>Inicias una rafaga de ataques!")

        for i in range(3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")

        if vida_enemigo < 0:
            vida_enemigo = 0


    # curar
    elif opcion == 3:
        print("\nIntentando curarse...")

        if pociones_vida > 0:
            vida_gladiador += 30
            pociones_vida -= 1
            print("Te curaste +30 HP")
            print(f"Pociones restantes: {pociones_vida}")
        else:
            print("No quedan pociones! Pierdes el turno")

    # turno del enemigo (ataque)
    if vida_enemigo > 0:
        print("\nEl enemigo contraataca por 12 puntos!")

        vida_gladiador -= danio_base_enemigo

        if vida_gladiador < 0:
            vida_gladiador = 0

        print(f"El enemigo te ataco por {danio_base_enemigo} de daño!")

# fin del juego
print()

if vida_gladiador > 0:
    print(f"VICTORIA! {nombre} ha ganado la batalla")
else:
    print("DERROTA. Has caido en combate")
