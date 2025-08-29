# 3. Área de triángulo
def area_triangulo(base, altura):
    area = (base * altura) / 2
    print("Área del triángulo:", area)



print("\n3. Área de Triángulo")
base = float(input("Ingresa la base del triángulo: "))
altura = float(input("Ingresa la altura del triángulo: "))
area_triangulo(base, altura)