# 7. Verificar acceso por edad
def verificar_acceso(edad):
    if edad >= 18:
        print("Acceso permitido")
    else:
        print("Acceso denegado")

print("\n7. Verificar acceso")
edad = int(input("Ingresa tu edad: "))
verificar_acceso(edad)