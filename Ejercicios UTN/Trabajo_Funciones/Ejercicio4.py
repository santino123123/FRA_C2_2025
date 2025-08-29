# 4. Ordenar números de mayor a menor
def buscar_mayor(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        if num2 >= num3:
            print(num1, num2, num3)
        else:
            print(num1, num3, num2)
    elif num2 >= num1 and num2 >= num3:
        if num1 >= num3:
            print(num2, num1, num3)
        else:
            print(num2, num3, num1)
    else:
        if num1 >= num2:
            print(num3, num1, num2)
        else:
            print(num3, num2, num1)



print("\n4. Ordenar números de mayor a menor")
n1 = int(input("Número 1: "))
n2 = int(input("Número 2: "))
n3 = int(input("Número 3: "))
buscar_mayor(n1, n2, n3)
