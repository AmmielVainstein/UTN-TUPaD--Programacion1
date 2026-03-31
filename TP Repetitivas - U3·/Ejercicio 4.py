energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_forzar = 0

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    nombre = input("Nombre no válido. Ingrese solamente letras: ")
print(f"\nBienvenido agente {nombre.title()}. ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma and tiempo <= 3:
        print("\nHas activado la alarma y el sistema se ha bloqueado. ¡Pierdes!.")
        break

    print(f"\nESTADO ACTUAL:\nEnergía: {energia} \nTiempo: {tiempo} \nCerraduras abiertas: {cerraduras_abiertas}/3")

    if alarma: 
        print("¡ATENCIÓN: ALARMA ACTIVADA!")

    print("\n¿Cómo seguimos? Elija próxima acción: \n")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
        
    opcion = input("\nSeleccione acción: ")

    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
        opcion = input("Opción inválida. Ingrese 1, 2 o 3: ")


    if opcion == "1":
        contador_forzar += 1
        energia -= 20
        tiempo -= 2
            
        if contador_forzar == 3:
            alarma = True
            print("\n¡La cerradura se bloqueó por forzarla tanto! Alarma activada.")
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elija un número (1-3): ")
                while not riesgo.isdigit():
                    riesgo = input("Ingrese un número válido (1-3): ")
                if riesgo == "3":
                    alarma = True
                    print("¡Activaste la alarma al forzar!")
                
            if not alarma:
                cerraduras_abiertas += 1
                print("\n\n¡Abriste una cerradura!")

    elif opcion == "2":
        contador_forzar = 0
        energia -= 10
        tiempo -= 3
            
        print("Hackeando...")
        
        for i in range(1, 5):
            print(f"Paso {i}...")
            codigo_parcial += "A"
            
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Código completado! Una cerradura se abrió.")


    elif opcion == "3":
        contador_forzar = 0
        tiempo -= 1
            
        if energia + 15 > 100:
            energia = 100
        else:
            energia += 15
            
        if alarma:
            energia -= 10
            print("Cuidado, la alarma dificulta la recuperación.")
        
        else:
            print("\nBuen descanso. ¡Seguimos!")

if cerraduras_abiertas == 3:
    print(f"¡FELICITACIONES AGENTE {nombre.title()}! Has logrado abrir la bóveda.")
elif energia <= 0:
    print("¡DERRORTA! Te quedaste sin energía.")
elif tiempo <= 0:
    print("Se acabó el tiempo. GAME OVER")