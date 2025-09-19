matriz_personas = [
    ["Eugenia", 23, True, "f"],   # 0  Edad: (0, 1)
    ["Carlos", 32, False, "m"],   # 1  Edad: (1, 1)
    ["Patricia", 45, True, "f"]   # 2  Edad: (2, 1)
]

COLUMNA_NOMBRE = 0
COLUMNA_EDAD = 1
COLUMNA_ESTADO = 2
COLUMNA_SEXO = 3


matriz_personas[1][COLUMNA_EDAD] = 28

print("---------------------------")

for fila in range(len(matriz_personas)):
    print(f"{fila + 1}. Nombre: {matriz_personas[fila][COLUMNA_NOMBRE]} - Edad: {matriz_personas[fila][COLUMNA_EDAD]}")

for fila in range(len(matriz_personas)):
    for columna in range(len(matriz_personas[fila])):
        print(matriz_personas[fila][columna])
