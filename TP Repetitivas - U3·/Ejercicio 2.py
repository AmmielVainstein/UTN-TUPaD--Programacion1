usuario_correcto = "alumno"
contraseña_correcta = "Python123"

intentos = 1
acceso = False
while intentos <= 3 and acceso == False:
    print (f"\nIntento {intentos}/3: ")
    usuario = input("\nUsuario: ")
    contraseña = input("\nContraseña: ")
    

    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print ("\nAcceso concedido")
        acceso = True
    else:
        print("\nError: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("\nCuenta bloqueada")

else:
    opcion = ""
    
    while opcion != "4":
        print("\n\nElija la opción deseada: \n\n\n1) Ver estado de inscripción.  2) Cambio de contraseña.  3) Ver mensaje.  4 Salir.")
        opcion = input("\nOpción: ")

        if not opcion.isdigit():
            print("\nError: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("\nError: opción fuera de rango.")
        else: 
    
            if opcion == "1":
                print("\nInscrpto.")
    
            elif opcion == "2":
                nueva_contraseña = input("\nNueva contraseña: ")
    
                while len(nueva_contraseña) < 6:
                    print("\nContraseña incorrecta. Mínimo 6 caracteres. Intente nuevamente.")
                    nueva_contraseña = input("\nNueva contraseña: ")
    
                confirmacion = input("\nCorfirme nueva contraseña: ")
    
                if nueva_contraseña == confirmacion:
                    contraseña_correcta = nueva_contraseña
                    print("\nContraseña cambiada con éxito.")
    
                else:
                    print("\nError, Las contraseñas no coinciden. Cambio cancelado.")
    
    
            elif opcion == "3":
                print("\nPa´ atrás ni pa´ tomar impulso")
    
    
            elif opcion == "4":
                print("\nAdiós.\n\n")
