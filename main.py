from models import producto
from  controllers import producto_controller

def menu():
    print("\nCRUD Productos ")
    print("1. Listar productos")
    print("2. Crear producto")
    print("3. Editar producto")
    print("4. Eliminar producto")
    print("5. Salir")

def listar():
    productos = producto.obtener_todos()
    if not productos:
        print("No hay productos registrados de momento vaya a crear alguno")
    for p in productos:
        print(f"[{p['id']}] {p['nombre']} - ${p['precio']} - Stock: {p['stock']} - {p['categoria']}")

def crear():
    nombre = input("Nombre: ")
    precio = input("Precio: ")
    stock = input("Stock: ")
    categoria = input("Categoria: ")
    error = producto_controller.validar(nombre, precio, stock)
    if error:
        print(f"Error:  {error}") 
        return
    producto.crear(nombre, float(precio), int(stock), categoria)
    print("Producto creado.")

def editar():
    try:
        id = int(input("ID del producto a editar: "))
    except ValueError:
        print("ID invalido.")
        return
    actual = producto.obtener_por_id(id)
    if not actual:
        print("No existe un producto con ese ID revisa la lista antes de volver xd ")
        return
    print(f"Editando: {actual['nombre']} (deja vacio para mantener el valor actual)")
    nombre = input(f"Nombre [{actual['nombre']}]: ") or actual['nombre']
    precio = input(f"Precio [{actual['precio']}]: ") or actual['precio']
    stock = input(f"Stock [{actual['stock']}]: ") or actual['stock']
    categoria = input(f"Categoria [{actual['categoria']}]: ") or actual['categoria']
    error = producto_controller.validar(nombre, precio, stock)
    if error:
        print(f"Error: {error}")
        return
    producto.actualizar(id, nombre, float(precio), int(stock), categoria)
    print("Producto actualizado.")

def eliminar():
    try:
        id = int(input("ID del producto a eliminar: "))
    except ValueError:
        print("ID invalido.")
        return
    producto.eliminar(id)
    print("Producto eliminado.")

def main():
    producto.inicializar()
    while True:
        menu()
        opcion = input("Elige una opcion: ")
        if opcion == '1':
            listar()
        elif opcion == '2':
            crear()
        elif opcion == '3':
            editar()
        elif opcion == '4':
            eliminar()
        elif opcion == '5':
            print("Adios.")
            break
        else:
            print("Opcion invalida.")

if __name__ == '__main__':
    main()