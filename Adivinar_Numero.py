#Solicitar al usuario que adivine un número entre 1 y 100
import random
secreto = random.randint(1, 100)
while True:
    intento=int(input("Adivina el número secreto (entre 1 y 100): "))
    if intento < secreto:
        print("El número secreto es mayor. Intenta de nuevo.")
    elif intento > secreto:
        print("El número secreto es menor. Intenta de nuevo.")
    else:
        print("¡Felicidades! Adivinaste el número secreto:", secreto)
        break
print("Juego terminado. El numero secreto era:", secreto)