# EJERCICIO 1 — Caja del Kiosco

# 1 - nombre del cliente 
nombre = input("Ingrese nombre del cliente: ")

# not = entra al while si es invalido, repite hasta que esté bien
while not nombre.isalpha(): #valido letras
    print("Error: el nombre solo puede contener letras y no puede estar vacio")
    nombre = input("Ingrese nombre del cliente: ")

# 2 - cantidad de productos a comprar
cant_product = input("Ingrese la cantidad de productos que desea comprar: ")

# isdigit() = valido num (entero positivo)
while not cant_product.isdigit() or int(cant_product) <= 0:
    print("Error: ingrese un numero entero mayor a 0")
    cant_product = input("Ingrese la cantidad de productos que desea comprar: ")

cantidad = int(cant_product)
total_sin_descuento = 0
total_con_descuento = 0

# 3 - Productos
for i in range(1, cantidad + 1):
    precio_product = input(f"Producto {i} - Precio: ")

    # validacion de precio 
    while not precio_product.isdigit(): 
        print("Error: ingrese un numero entero positivo")
        precio_product = input(f"Producto {i} - Precio: ")

    precio = int(precio_product)
    total_sin_descuento += precio

    #descuento = input(f"Producto {i} - Precio: {precio}  Descuento (S/N): ").lower() = visualmente no queda bien
    descuento = input("¿Tiene descuento? (S/N): ").lower()

    # while descuento not in ("s", "n"): (otra op)
    while descuento != "s" and descuento != "n":
        print("Error: ingrese 'S' si tiene descuento o 'N' si no tiene descuento")
        #descuento = input(f"Producto {i} - Precio: {precio}  Descuento (S/N): ").lower()
        descuento = input("¿Tiene descuento? (S/N): ").lower()

    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    total_con_descuento += precio_final

# 4 -
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"\nCliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")