# Trabajo con Arrays - 10 Ejercicios
# Programación estructurada clásica (sin funciones mágicas)

def ejercicio1():
    numeros = [0] * 5
    for i in range(5):
        numeros[i] = int(input("Ingrese un número: "))
    print("Contenido del array:")
    for i in range(5):
        print(numeros[i])

def ejercicio2():
    numeros = [0] * 10
    suma = 0
    for i in range(10):
        numeros[i] = int(input("Ingrese un número: "))
        suma = suma + numeros[i]
    print("La suma de todos los elementos es:", suma)

def ejercicio3():
    numeros = [0.0] * 6
    suma = 0.0
    for i in range(6):
        numeros[i] = float(input("Ingrese un número real: "))
        suma = suma + numeros[i]
    promedio = suma / 6
    print("El promedio es:", promedio)

def ejercicio4():
    numeros = [0] * 8
    contador = 0
    for i in range(8):
        numeros[i] = int(input("Ingrese un número: "))
        if numeros[i] > 100:
            contador = contador + 1
    print("Cantidad de valores mayores a 100:", contador)

def ejercicio5():
    numeros = [0] * 10
    for i in range(10):
        numeros[i] = int(input("Ingrese un número: "))
    buscado = int(input("Ingrese el número a buscar: "))
    encontrado = False
    for i in range(10):
        if numeros[i] == buscado:
            print("Número encontrado en la posición:", i)
            encontrado = True
    if encontrado == False:
        print("El número no se encuentra en el array.")

def ejercicio6():
    numeros = [0] * 7
    for i in range(7):
        numeros[i] = int(input("Ingrese un número: "))
    mayor = numeros[0]
    posicion = 0
    for i in range(1, 7):
        if numeros[i] > mayor:
            mayor = numeros[i]
            posicion = i
    print("El mayor es:", mayor, "en la posición:", posicion)

def ejercicio7():
    numeros = [0] * 6
    for i in range(6):
        numeros[i] = int(input("Ingrese un número: "))
    print("Array invertido:")
    for i in range(5, -1, -1):
        print(numeros[i])

def ejercicio8():
    a = [0] * 5
    b = [0] * 5
    iguales = True
    print("Cargar el primer array:")
    for i in range(5):
        a[i] = int(input("Número: "))
    print("Cargar el segundo array:")
    for i in range(5):
        b[i] = int(input("Número: "))
    for i in range(5):
        if a[i] != b[i]:
            iguales = False
    if iguales == True:
        print("Los arrays son iguales.")
    else:
        print("Los arrays NO son iguales.")

def ejercicio9():
    numeros = [0] * 10
    for i in range(10):
        numeros[i] = int(input("Ingrese un número: "))
    for i in range(10):
        if numeros[i] % 2 == 0:
            numeros[i] = 0
    print("Array resultante:")
    for i in range(10):
        print(numeros[i])

def ejercicio10():
    def buscar(array, valor):
        for i in range(len(array)):  
            if array[i] == valor:
                return i
        return -1

    numeros = [0] * 10
    for i in range(10):
        numeros[i] = int(input("Ingrese un número: "))
    buscado = int(input("Ingrese el valor a buscar: "))
    posicion = buscar(numeros, buscado)
    if posicion != -1:
        print("El valor se encuentra en la posición:", posicion)
    else:
        print("El valor no está en el array.")

