nombre = input("---Bienvenido a La Arena Del Gladiador.---\nIngrese nombre el nombre de su gladiador: ")
while not nombre.isalpha() or nombre == "":
    nombre = input("Error. Ingrese solamente letras.\nNombre del gladiador: ")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12
turno_gladiador = True

while vida_gladiador > 0 and vida_enemigo > 0:
    if turno_gladiador:
        print(f"\n\n---TURNO DE {nombre.upper()}---")
        print(f"\n\nVida {nombre.title()}: {vida_gladiador} -- Vida Enemigo: {vida_enemigo} -- Pociones restantes: {pociones}")
        print("")
        print("Elija la acción:\n1. Ataque Pesado\n2. Ráfaga Veloz\n3. Curar")

        opcion = input("Opción: ")
        while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
            opcion = input("Error. Ingrese 1, 2 o 3: ")

        if opcion == "1":
            danio = float(ataque_pesado)
            if vida_enemigo < 20:
                danio = ataque_pesado * 1.5
                print("¡GOLPE CRÍTICO!")
            vida_enemigo -= int(danio)
            print(f"\n\n\n¡{nombre} ataca por {danio} puntos!")           
        
        elif opcion == "2":
            print("¡Ráfaga Veloz!")
            for i in range(3):
                vida_enemigo -= 5
                print("Golpe conectado por 5 de daño!!")

        elif opcion == "3":
            if pociones > 0:
                vida_gladiador += 30
                pociones -= 1
                print("¡Has recuperado 30 de vida!")
            else:
                print("¡No te quedan pociones!")

        turno_gladiador = False

    else:
        print("\n---TURNO DEL ENEMIGO---")
        vida_gladiador -= ataque_enemigo
        print(f"\n\n¡El enemigo te atacó por {ataque_enemigo} puntos!\n")
        
        turno_gladiador = True

if vida_gladiador > 0:
    print(f"\n¡VICTORIA! {nombre.title()} ha ganado.")
else:
    print(f"\nDERROTA. {nombre.title()} caído en combate.")