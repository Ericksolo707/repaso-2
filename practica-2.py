productos = []

def crear_producto():
    codigo = input ("codigo: ")
    nombre = input ("nombre: ")
    precio = float(input("precio: "))
    productos.append({"codigo": codigo, "nombre": nombre, "precio": precio})
    print ("producto agregado con exito.\n")
    
def listar_productos():
    if not productos:
        print ("no hay productos registrados.\n")
        return 
    for p in productos:
        print(f"codigo: {p['codigo']} | Nombre: {p['nombre']} | Precio: {p['precio']}")
    print()
        
def eliminar_producto():
    codigo = input("codigo del producto a eliminar: ")
    for p in productos:
        if p["codigo"]==codigo:
            productos.remove(p)
            print("producos eliminado.\n")
            return
    print("producto no encontrado.\n")
            
def menu():
    while True:
        print("----MENÚ---")
        print("1. Crear producto")
        print("2. listar producto")
        print("3. eliminar producto") 
        print("4. salir") 
        
        opcion = input("Elige una opcion: ")
            
        if opcion == "1":
                    crear_producto()
        elif opcion == "2":
                    listar_productos()
        elif opcion == "3":
                    eliminar_producto()
        elif opcion == "4":
                    break 
        else:
            print("opcion invalida.\n") 
            
menu()            
                                            
                        
                
            
            