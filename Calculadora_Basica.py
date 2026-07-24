#Calculadora para sumar, restar, multiplicar y dividir dos números
while True:
    print("Seleccione la operación que desea realizar:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    Opcion = int(input("Ingrese el número de la operación: "))
    if Opcion == 5:
        break
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    match Opcion    :
        case 1:
            print("El resultado de la suma es:", {num1 + num2})
        case 2:
            print(f"El resultado de la resta es:", {num1 - num2})
        case 3:
            print(f"El resultado de la multiplicación es:", {num1 * num2})
        case 4:
            if num2 != 0:
                print(f"El resultado de la división es:", {num1 / num2})
            else:
                print("Error: No se puede dividir entre cero.")
    resp = input("¿Desea realizar otra operación? (s/n): ").lower()
    if resp == 'n':
        break