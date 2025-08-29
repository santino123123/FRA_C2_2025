# 6. Convertir minutos a horas y minutos
def convertir_minutos(minutos):
    horas = minutos // 60
    minutos_restantes = minutos % 60
    print(minutos, "minutos equivalen a", horas, "hora(s) y", minutos_restantes, "minuto(s)")


print("\n6. Convertir minutos a horas y minutos")
minutos = int(input("Ingresa la cantidad de minutos: "))
convertir_minutos(minutos)