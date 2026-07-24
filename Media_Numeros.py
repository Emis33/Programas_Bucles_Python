#Generar una media de todos los numeros ingresados por el usuario y parar cuando el usuario ingrese 
#un numero negativo
suma = 0
contador = 0
while True:
    num = float(input("Ingrese un número (ingrese un número negativo para salir): "))
    if num < 0:
        break
    elif num >= 0:
        suma += num
        contador += 1
if contador > 0:
    media = suma / contador
    print("La media de los números ingresados es:", media)
else:
    print("No se ingresaron números positivos.")