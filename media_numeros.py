#Media de numeros positivos
suma = 0
contador = 0

while True:
    num = float(input("Numeros positivos (Negativo para salir): "))
    if num < 0:
        break
    if num > 0:
        suma = suma + num
        contador += 1
if contador > 0:
    media = suma / contador
    print("Media: ", media)
else:
    print("No se ingresaron positivos")
