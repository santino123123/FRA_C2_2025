# ==============================
# SISTEMA DE CATÁLOGO DE BIBLIOTECA
# ==============================

# ---- MENÚ ----
def mostrar_menu():
    print("\n===== Sistema de Catálogo de Biblioteca =====")
    print("1. Cargar títulos y ejemplares")
    print("2. Mostrar catálogo completo")
    print("3. Consultar disponibilidad")
    print("4. Listar títulos agotados")
    print("5. Agregar un nuevo título")
    print("6. Actualizar ejemplares (préstamo / devolución)")
    print("7. Salir")


# ---- OPCIÓN 1 ----
def cargar_titulos(titulos, ejemplares, cantidad_libros):
    print("\n--- Cargar títulos y ejemplares ---")
    while cantidad_libros < 20:
        titulo = input("Ingrese el título (o 'fin' para terminar): ")
        if titulo == "fin":
            break
        ejemplar = int(input("Ingrese la cantidad de ejemplares: "))
        titulos[cantidad_libros] = titulo
        ejemplares[cantidad_libros] = ejemplar
        cantidad_libros += 1
    return cantidad_libros


# ---- OPCIÓN 2 ----
def mostrar_catalogo(titulos, ejemplares, cantidad_libros):
    print("\n--- Catálogo completo ---")
    if cantidad_libros == 0:
        print("No hay libros cargados.")
    else:
        for i in range(cantidad_libros):
            print(titulos[i], "→", ejemplares[i], "copias")


# ---- OPCIÓN 3 ----
def consultar_disponibilidad(titulos, ejemplares, cantidad_libros):
    print("\n--- Consultar disponibilidad ---")
    titulo = input("Ingrese el título a buscar: ")
    encontrado = False
    for i in range(cantidad_libros):
        if titulos[i] == titulo:
            print("El libro", titulo, "tiene", ejemplares[i], "copias.")
            encontrado = True
    if not encontrado:
        print("El libro no se encuentra en el catálogo.")


# ---- OPCIÓN 4 ----
def listar_agotados(titulos, ejemplares, cantidad_libros):
    print("\n--- Títulos agotados ---")
    agotados = 0
    for i in range(cantidad_libros):
        if ejemplares[i] == 0:
            print(titulos[i])
            agotados += 1
    if agotados == 0:
        print("No hay títulos agotados.")


# ---- OPCIÓN 5 ----
def agregar_titulo(titulos, ejemplares, cantidad_libros):
    print("\n--- Agregar un nuevo título ---")
    if cantidad_libros >= 20:
        print("No se pueden agregar más libros (máximo 20).")
    else:
        titulo = input("Ingrese el nuevo título: ")
        ejemplar = int(input("Ingrese la cantidad de ejemplares: "))
        titulos[cantidad_libros] = titulo
        ejemplares[cantidad_libros] = ejemplar
        cantidad_libros += 1
    return cantidad_libros


# ---- OPCIÓN 6 ----
def actualizar_ejemplares(titulos, ejemplares, cantidad_libros):
    print("\n--- Actualizar ejemplares ---")
    titulo = input("Ingrese el título a modificar: ")
    encontrado = False
    for i in range(cantidad_libros):
        if titulos[i] == titulo:
            nuevo = int(input("Ingrese la nueva cantidad de ejemplares: "))
            ejemplares[i] = nuevo
            print("Ejemplares actualizados correctamente.")
            encontrado = True
    if not encontrado:
        print("El libro no se encuentra en el catálogo.")


# ---- PROGRAMA PRINCIPAL ----
def main():
    titulos = [""] * 20
    ejemplares = [0] * 20
    cantidad_libros = 0

    opcion = 0
    while opcion != 7:
        mostrar_menu()
        opcion = int(input("Elija una opción: "))

        if opcion == 1:
            cantidad_libros = cargar_titulos(titulos, ejemplares, cantidad_libros)
        elif opcion == 2:
            mostrar_catalogo(titulos, ejemplares, cantidad_libros)
        elif opcion == 3:
            consultar_disponibilidad(titulos, ejemplares, cantidad_libros)
        elif opcion == 4:
            listar_agotados(titulos, ejemplares, cantidad_libros)
        elif opcion == 5:
            cantidad_libros = agregar_titulo(titulos, ejemplares, cantidad_libros)
        elif opcion == 6:
            actualizar_ejemplares(titulos, ejemplares, cantidad_libros)
        elif opcion == 7:
            print("Saliendo del sistema...")
        else:
            print("Opción inválida. Intente de nuevo.")


main()
