#Calcular factorial
num = int(input("Ingrese un numero: "))
factorial = 1
if num < 0:
    print("No hay factorial de numeros negativos")
else:
    for i in range (1, num + 1):
        factorial *= i
print("El factorial del numero es: ", factorial)