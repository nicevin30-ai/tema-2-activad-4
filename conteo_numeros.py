#Conteo de numeros
n = int(input("Cuantos numeros ingresara? "))
mayores = 0
menores = 0
iguales = 0

for i in range (n):
    num = int(input("Numero: "))
    if num > 0:
        mayores += 1
    elif num < 0:
        menores += 1
    else:
        iguales += 1

print("Mayores: ", mayores)
print("Menores: ", menores)
print("Iguales: ", iguales)