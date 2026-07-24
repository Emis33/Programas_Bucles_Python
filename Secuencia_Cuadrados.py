#Conseguir todos los cuadrados de todos los numeros desde el 1 hasta el numero que el usuario ingrese
numero = int(input("Ingrese un número postivo: "))
i=1
while True:
    print("El cuadrado de", i, "es:", i**2)
    i+=1
    if i>numero:
        break
print("Se han mostrado todos los cuadrados desde 1 hasta", numero) 