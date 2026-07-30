#Secuencia de cuadrados
n = int(input("Numero positivo: "))
i = 1

while True:
    print(i ** 2)
    i += 1
    if i > n:
        break
print("Secuencia de cuadrados ", n, " veces")