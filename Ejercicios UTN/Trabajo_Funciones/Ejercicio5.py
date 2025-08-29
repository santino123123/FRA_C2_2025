# 5. Verificar si es par
def es_par(numero):
    if numero % 2 == 0:
        print("El número es par")
    else:
        print("El número es impar")



print("\n5. Verificar si un número es par")
num = int(input("Ingresa un número: "))
es_par(num)