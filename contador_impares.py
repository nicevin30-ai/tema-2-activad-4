#Contador de numeros impares
n = int(input("Numero positivo: "))
i = 1

while True:
    if i % 2 != 0:
        print(i, end = " ")
    i += 1
    if i > n:
        break
print("\nSe mostraron los impares hasta ", n)
