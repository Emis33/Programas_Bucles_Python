#Programa que evalue cuantos de los numeros ingresador por el usuario son positivos, negativos o cero
n = int(input("¿Cuantos números desea evaluar?: "))
mayores = 0
menores = 0
iguales = 0
for i in range (n):
    num = float(input("Ingrese el número: "))
    if num > 0:
        mayores += 1
    elif num < 0:
        menores += 1
    else:
        iguales += 1
print("Cantidad de números positivos:", mayores)
print("Cantidad de números negativos:", menores)
print("Cantidad de números iguales a cero:", iguales)