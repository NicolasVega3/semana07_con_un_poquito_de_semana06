from pickle import TRUE


def ejer4():
    g = input("Genere una contraseña: ")

    print("-------------------------------")
    print("      VÁLIDE SU CONTRASEÑA     ")
    print("    1. Ud. tiene 3 intentos   ")
    print("-------------------------------")

    intentos = 3

    while intentos > 0:
        c = input("\nIngrese su contraseña: ")

        if g == c:
            print("\nAcceso concebido! Bienvenido.")
            break
        else:
            intentos-=1
            print(f"Contraseña incorrecta. Tienes {intentos} intentos: )")

    else: print("\nCerrando programa. Ud no puede ingresar al sistema")

#AHORA CHI SEMANA 7

def ejer5():
    p = i = 0
    while True:
        num=int(input("Ingrese número: "))

        if num < 0:
            break
        if(num%2==0): p+=1
        else: i+=1

    print("\nCantidad de pares: ",p)
    print("Cantidad de impares: ",i)

def ejer6():
    import random
    secreto = random.randint(1,20)
    intentos = 3

    print("**************************************************")
    print("*       BIENVENIDOS AL JUEGO ADIVINADOR          *")
    print("*                                                *")
    print("* 1. Ud debe de adivinar el número entre 1 y 20  *")
    print("* 2. Ud tiene 3 intentos                         *")
    print("* 3.Se le proporcionara una pista por cada falla *")
    print("**************************************************")

    while intentos >0:
        num =int(input("\nIngrese número: "))

        if num == secreto:
            print("\nAdivinaste el número!")
            break
        else:
            intentos-=1
            if num < secreto:
                print(f"Pista: El número es mayor. Ud tiene {intentos} intentos ")
            else:
                print(f"Pista: El número es menor. Ud. tiene {intentos} intentos")
    else: print("\nNo lograste adivinar el número ",secreto)

def ejer7():
    while True:
        num = int(input("Ingrese número: "))
        suma = 0

        for i in range(1, num+1):
            suma += i
            print(i, end=" ")
        print("\n\nSuma: ",suma)

        opc = input("\n¿Desea continuar? (presione N para salir): ")

        if opc == "N": break
ejer7()