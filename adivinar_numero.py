#Adivinar numero
import random
secreto = random.randint(1, 100)

while True:
    intento = int(input("Adivine el numero (1-100): "))
    if intento < secreto:
        print("Demasiado bajo")
    elif intento > secreto:
        print("Demasiado alto")
    else:
        print("Correcto")
        break
print("El numero era ", secreto)