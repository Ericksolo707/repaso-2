productos = []

def crear_producto():
    codigo = input("Código: ")
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    productos.append({"codigo": codigo, "nombre": nombre, "precio": precio})
    print("Producto agregado con éxito.\n")

def listar_productos():
    if not productos:
        print("No hay productos registrados.\n")
        return
    for p in productos:
        print(f"Código: {p['codigo']} | Nombre: {p['nombre']} | Precio: {p['precio']}")
    print()

def eliminar_producto():
    codigo = input("Código del producto a eliminar: ")
    for p in productos:
        if p["codigo"] == codigo:
            productos.remove(p)
            print("Producto eliminado.\n")
            return
    print("Producto no encontrado.\n")

def menu():
    while True:
        print("---- MENÚ ----")
        print("1. Crear producto")
        print("2. Listar productos")
        print("3. Eliminar producto")
        print("4. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            listar_productos()
        elif opcion == "3":
            eliminar_producto()
        elif opcion == "4":
            break
        else:
            print("Opción inválida.\n")

menu()
