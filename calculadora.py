#Calculadora basica
while True:
    print("1.- Suma\n2.- Resta\n3.- Multiplicacion\n4.- Division\n5.- Salir")
    op = int(input("Opcion: "))
    if op == 5:
        break
    a = float(input("Primer numero: "))
    b = float(input("Segundo numero "))
    match op:
        case 1:
            print(a + b)
        case 2:
            print(a - b)
        case 3: 
            print( a * b)
        case 4:
            if b != 0:
                print(a/b)
            else:
                print("Error, division entre cero")
    resp = input("Desea continuar s/n: ").lower()
    if resp == "n":
        break