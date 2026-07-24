#Programa que calcula el factorial de un número ingresado por el usuario
num = int(input("Ingrese un número para calcular su factorial: "))
factorial = 1
if num < 0:
    print("El factorial no está definido para números negativos.")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("El factorial de", num, "es:", factorial)