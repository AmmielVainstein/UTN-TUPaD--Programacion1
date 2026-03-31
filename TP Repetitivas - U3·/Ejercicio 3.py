lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese el nombre del operador: ")
opcion = ""

while operador == "" or not operador.isalpha():
    operador = input("Error. Ingrese un nombre válido: ")

while opcion != "5":
        print(f"\nAGENDA DE TURNOS DE {operador.upper()}:")
        print("\n\nElija la opción deseada: \n\n\n1) Reservar turno.  2) Cancelar turno.  3) Ver agenda del día.  4 Ver resumen general. 5) Cerrar sistema.")
        opcion = input("\nOpción: ")
        while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5"):
            opcion = input("\nError. Ingrese una opción entre 1 y 5: ")

        
        if opcion == "1":
            dia = input("\nElija el día deseado (Ingrese 1 para lunes o 2 para martes):")
            if dia == "1" or dia == "2":
                paciente = input("\nNombre del paciente: ")
                while not paciente.isalpha():
                    paciente = input("Error. Ingrese sólo letras.\nNombre del paciente: ")
                    
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4 or paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("Error: El paciente ya tiene un turno asignado.")
                
                else:
                    if dia == "1":
                        if lunes1 == "": lunes1 = paciente; print("\nTurno asignado el dia lunes.")
                        elif lunes2 == "": lunes2 = paciente; print("\nTurno asignado el dia lunes.")
                        elif lunes3 == "": lunes3 = paciente; print("\nTurno asignado el dia lunes.")
                        elif lunes4 == "": lunes4 = paciente; print("\nTurno asignado el dia lunes.")
                        else: print("\nNo hay turnos disponibles para el día lunes.")
                    else:
                        if martes1 == "": martes1 = paciente; print("\nTurno asignado el dia martes.")
                        elif martes2 == "": martes2 = paciente; print("\nTurno asignado el dia martes.")
                        elif martes3 == "": martes3 = paciente; print("\nTurno asignado el dia martes.")
                        else: print("\nNo hay turnos disponibles para el día martes.")
            else:
                print("\nDía no válido.")        
        
        
        elif opcion == "2":
                
            dia_cancelar = input("\nElija el día del turno a cancelar. (Ingrese 1 para lunes o 2 para martes): ")
            nom = input("\nNombre del paciente: ")
            
            if dia_cancelar == "1":
                if nom == lunes1: 
                    lunes1 = ""
                    print("\nTurno cancelado exitosamente.")
                elif nom == lunes2: 
                    lunes2 = ""
                    print("\nTurno cancelado exitosamente.")
                elif nom == lunes3:
                    lunes3 = ""
                    print("\nTurno cancelado exitosamente.")
                elif nom == lunes4:
                    lunes4 = ""
                    print("\nTurno cancelado exitosamente.")
                else: print("\nPaciente no encontrado.")
            
            elif dia_cancelar == "2":
                if nom == martes1:
                    martes1 = ""
                    print("\nTurno cancelado exitosamente.")
                elif nom == martes2:
                    martes2 = ""
                    print("\nTurno cancelado exitosamente.")
                elif nom == martes3:
                    martes3 = ""
                    print("\nTurno cancelado exitosamente.")
                else: print("\nPaciente no encontrado.")    

        
        elif opcion == "3":
            dia_consultar = input("\nElija el día de la agenda que desea consultar (Ingrese 1 para lunes o 2 para martes): ")
            if dia_consultar == "1":
                print(f"Agenda día lunes\nTurno 1: {lunes1 if lunes1 else 'Libre'}\nTurno 2: {lunes2 if lunes2 else 'Libre'}\nTurno 3: {lunes3 if lunes3 else 'Libre'}\nTurno 4: {lunes4 if lunes4 else 'Libre'}")
            elif dia_consultar == "2":
                print(f"Agenda día martes\nTurno 1: {martes1 if martes1 else 'Libre'}\nTurno 2: {martes2 if martes2 else 'Libre'}\nTurno 3: {martes3 if martes3 else 'Libre'}")

        
        elif opcion == "4":
        
            ocupados_lunes = 0
        
            if lunes1 != "": 
                ocupados_lunes = ocupados_lunes + 1
            if lunes2 != "": 
                ocupados_lunes = ocupados_lunes + 1
            if lunes3 != "": 
                ocupados_lunes = ocupados_lunes + 1
            if lunes4 != "": 
                ocupados_lunes = ocupados_lunes + 1
            
            ocupados_martes = 0
            if martes1 != "": 
                ocupados_martes = ocupados_martes + 1
            if martes2 != "": 
                ocupados_martes = ocupados_martes + 1
            if martes3 != "": 
                ocupados_martes = ocupados_martes + 1
            
            print(f"Lunes:\n\nTurnos ocupados: {ocupados_lunes}\nTurnos libres: {4 - ocupados_lunes}")
            print(f"Martes:\n\nTurnos ocupados: {ocupados_martes}\nTurnos libres: {3 - ocupados_martes}")
        
            if ocupados_lunes > ocupados_martes:
                print("Día con más turnos ocupados: Lunes")
            elif ocupados_martes > ocupados_lunes:
                print("Día con más turnos ocupados: Martes")
            else:
                print("Ambos días tienen la misma cantidad de turnos ocupados.")