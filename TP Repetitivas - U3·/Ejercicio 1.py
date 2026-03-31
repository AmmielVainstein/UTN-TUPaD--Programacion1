nombre = input("Ingrese su nombre: ")


while nombre == "" or not nombre.isalpha():
    print("Error: El nombre debe contener solo letras.")
    nombre = input("Por favor, ingrese un nombre válido: ")

cantidad = input("Ingrese la cantidad de productos a comprar: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: La cantidad de productos debe ser un número entero positivo.")
    cantidad = input("Por favor, ingrese una cantidad válida:")

cantidad = int(cantidad) 


total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad+1):
    print(f"\nProducto {i}:")

    precio = input(f"Ingrese el precio: ")
    while not precio.isdigit() or int(precio) <= 0:
        print("Error: Ingrese un número entero positivo.")
        precio = input(f"Ingrese un precio válido: ")
    
    precio = int(precio)

    total_sin_descuento += precio

    descuento = input ("¿Producto con descuento? (S/N): ").lower()
    while descuento != "s" and descuento != "n":
        print("Error. Ingrese S para 'sí' o N para 'no'")
        descuento = input("¿Producto con descuento? (S/N): ").lower()

    if descuento == "s":
        
        precio_con_descuento = precio * 0.90
        total_con_descuento += precio_con_descuento
    else:
        
        total_con_descuento += precio


ahorro_total = total_sin_descuento - total_con_descuento

promedio = total_con_descuento / cantidad

print(f"\nCliente: {nombre.title()}")
print(f"Cantidad de productos: {cantidad}")
print(f"Total sin descuentos: ${total_sin_descuento: .2f}")
print(f"Total con descuentos = ${total_con_descuento: .2f}")
print(f"Ahorro total = ${ahorro_total: .2f}")
print(f"Precio promedio por producto = ${promedio: .2f}")