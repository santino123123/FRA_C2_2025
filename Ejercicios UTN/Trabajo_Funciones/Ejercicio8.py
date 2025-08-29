# 8. Calcular edad
def calcular_edad(año_nacimiento):
    anio_actual = 2025
    edad = anio_actual - año_nacimiento
    print("Tu edad es:", edad)



print("\n8. Calcular edad")
año_nac = int(input("Ingresa tu año de nacimiento: "))
calcular_edad(año_nac)