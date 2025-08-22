# #Ejemplos cico while y for
# #while


# numero = int(input("Ingrese un numero: "))

# while numero <100:
#     print(numero)
#     numero = int(input("Ingrese un numero: "))

# #while numero <100 and numero >50:
# #   print(numero)
# #   numero = int(input("Ingrese un numero: "))


# numero = int(input("Ingresar numeros positivos: "))

# if numero > 0:
#     control = True

# while control:
#     numero = int(input("Ingresar numeros positivos: "))
#     if numero > 0:
#         control = True
#     else:
#         control = False



# contador_positivo = 0 
# contador_negativo = 0

# numero = int(input("Ingresar numeros,corta con 0 "))
# while numero != 0:
#     if numero > 0:
#         contador_positivo += 1
#     elif numero < 0 :
#         contador_negativo += 1

#     numero = int(input("Ingresar numeros,corta con 0 "))

# total = 0 


# while True:
#     monto = float(input("Ingresar valor de los productos: "))
#     total += monto
#     if monto == 0:
#         break


##########FOR#########


for x in range(3):
    nombre = input("Ingresar nombre de mascota: ")
    tipo = input("Que tipo de animal es: ")
    print(f"Animal {x+1}. {nombre} es un {tipo}")
