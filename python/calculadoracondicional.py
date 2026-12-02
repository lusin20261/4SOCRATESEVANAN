print("=============================")
print("Mi CALCULADORA DEL CUY")
print("=============================")

while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1. sumar")
    print("2. restar")
    print("3. salir")
    print("-----------------------")

    opción = input("Elige una opción:")

    if opción == "1":    
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1+num2)

    elif opción == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)

    elif opción == "3":
        print("¡Gracias por usar la calculadora!")
        break

    else:
        print("Opción incorecta.Intenta nuevamente")



print("=====================")
print("       ¡Hasta pronto!")
print("=====================")
