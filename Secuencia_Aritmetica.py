#Generacion de una secuencia aritmética
incio = int(input("Ingrese el primer término de la secuencia: "))
diferencia = int(input("Ingrese la diferencia entre los términos: "))
limite = int(input("Ingrese el límite de la secuencia: "))
num=incio
while True:
    print(num, end=" ")
    num += diferencia
    if num > limite:
        break
print("\nSecuencia Aritmetica desde", incio, "hasta", limite, "con diferencia de", diferencia, "finalizada.")