# Ejercicio 2  — “Acceso al Campus y Menú Seguro” 

# 1 - Defino credenciales
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

# 2 - Intentos para ingresar - Login
while intentos < 3:         
    usuario = input(f"Intento {intentos+1}/3 - Usuario: ") # queda mejor
    clave = input("Clave: ") # .strip() eliminar espacios al principio y final
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido")
        break
    else:
        print("Error: clave o usuario invalidos")
        intentos += 1
        
# 3 - bloqueo
if acceso == False:
    print("Cuenta bloqueada")
else:
    salir = False
    
    # 4 - Ingreso
    while salir == False:
        #print("\n1) Ver estado de inscripción  2) Cambiar clave  3) Mensaje 4) Salir") = no queda bien
        print("\n1) Ver estado de inscripcion") 
        print("2) Cambiar clave") 
        print("3) Mensaje") 
        print("4) Salir")

        opcion = input("Opcion: ")

        # Validación 
        while opcion.isdigit() == False:
            print("Entrada invalida. Ingrese un numero valido")
            opcion = input("Opción: ")

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error: opcion fuera del rango")

        elif opcion == 1:
            print("Estado: Inscripto")
            input("\nPresione Enter para continuar...")

        elif opcion == 2:
            nueva = input("Nueva clave: ")

            while len(nueva) < 6:
                print("Error: mínimo 6 caracteres")
                nueva = input("Nueva clave: ")

            confirmar = input("Confirmar clave: ")

            while nueva != confirmar:
                print("Error: no coinciden.")
                confirmar = input("Confirmar clave: ")

            clave_correcta = nueva
            print("Clave actualizada.")
            input("\nPresione Enter para continuar...")

        elif opcion == 3:
            print("Las especies que sobreviven no son las más fuertes, ni las más rápidas, ni las más inteligentes; sino aquellas que se adaptan mejor al cambio")
            input("\nPresione Enter para continuar...")

        elif opcion == 4:
            print("Sesion finalizada")
            salir = True