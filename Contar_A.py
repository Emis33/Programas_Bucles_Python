#Contar el numero de letras "A" en una palabra ingresada por el usuario
palabra = input("Ingrese una palabra: ").lower()
contador = 0
for letra in palabra:
    if letra == 'a':
        contador += 1
print("La palabra", palabra, "tiene", contador, "letras 'A'.")