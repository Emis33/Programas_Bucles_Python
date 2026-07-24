#Programa que enlista los números impares hasta un número dado por el usuario.
N=int(input("Ingrese un número entero positivo: "))
i=1
while True:
    if i % 2 != 0:
        print(i, end=" ")
    i += 1
    if i > N:
        break
print("\nPrograma finalizado. Se mostraron todos los números impares hasta", N)