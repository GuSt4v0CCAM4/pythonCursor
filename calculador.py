#1. pedir al usuario una operacion (suma,  resta, multiplicaccion, division)
#2. ejecute la operacion y muestre el resultado
#3. deebe repetirse hasta que el usuario escriba "salir"
print("Ingrese la operacion: ") 
operacion = input()
while operacion != "salir":
    if operacion == "suma":
        print("Ingrese el primer numero: ")
        numero1 = int(input())
        print("Ingrese el segundo numero: ")
        numero2 = int(input())
        resultado = numero1 + numero2
        print(f"El resultado de la suma es: {resultado}")
    elif operacion == "resta":
        print("Ingrese el primer numero: ")
        numero1 = int(input())
        print("Ingrese el segundo numero: ")
        numero2 = int(input())
        resultado = numero1 - numero2
        print(f"El resultado de la resta es: {resultado}")
    elif operacion == "multiplicacion": 
        print("Ingrese el primer numero: ")
        numero1 = int(input())
        print("Ingrese el segundo numero: ")
        numero2 = int(input())
        resultado = numero1 * numero2
        print(f"El resultado de la multiplicacion es: {resultado}")
    elif operacion == "division":
        print("Ingrese el primer numero: ")
        numero1 = int(input())
        print("Ingrese el segundo numero: ")
        numero2 = int(input())
        resultado = numero1 / numero2
        print(f"El resultado de la division es: {resultado}")
    else:
        print("Operacion no valida")    

