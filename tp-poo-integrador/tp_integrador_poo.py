class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.__cantidad = cantidad

    def mostrar_stock(self):
        return f"{self.nombre}: {self.__cantidad} unidades disponibles"

    def actualizar_stock(self, cantidad):
        if cantidad < 0 and abs(cantidad) > self.__cantidad:
            print("❌ No hay suficiente stock para realizar la operación.")
        else:
            self.__cantidad += cantidad
            print(f"✅ Stock actualizado. Nuevo stock de {self.nombre}: {self.__cantidad} unidades.")

    def get_cantidad(self):
        return self.__cantidad

    def mostrar_info(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio} | Stock: {self.__cantidad}"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        if not producto.nombre or producto.precio < 0:
            print("❌ Error: datos inválidos para el producto.")
            return
        self.productos.append(producto)
        print(f"✅ Producto '{producto.nombre}' agregado al inventario.")

    def buscar_producto(self, nombre):
        for p in self.productos:
            if p.nombre.lower() == nombre.lower():
                return p
        return None

    def mostrar_todos(self):
        if not self.productos:
            print("📦 No hay productos cargados en el inventario.")
        else:
            print("📋 Lista de productos:")
            for p in self.productos:
                print(p.mostrar_info())


def menu():
    inventario = Inventario()

    while True:
        print("\n--- SISTEMA DE CONTROL DE STOCK DE MAQUILLAJE ---")
        print("1. Agregar producto")
        print("2. Ver inventario")
        print("3. Actualizar stock")
        print("4. Consultar stock de un producto")
        print("5. Salir")

        opcion = input("👉 Elegí una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ").strip()
            try:
                precio = float(input("Precio del producto: "))
                cantidad = int(input("Cantidad inicial: "))
            except ValueError:
                print("❌ Error: ingresá valores numéricos válidos.")
                continue

            nuevo_producto = Producto(nombre, precio, cantidad)
            inventario.agregar_producto(nuevo_producto)

        elif opcion == "2":
            inventario.mostrar_todos()

        elif opcion == "3":
            nombre = input("Nombre del producto a actualizar: ").strip()
            producto = inventario.buscar_producto(nombre)
            if producto:
                try:
                    cantidad = int(input("Cantidad a agregar (+) o restar (-): "))
                    producto.actualizar_stock(cantidad)
                except ValueError:
                    print("❌ Error: ingresá un número válido.")
            else:
                print("❌ Producto no encontrado.")

        elif opcion == "4":
            nombre = input("Nombre del producto: ").strip()
            producto = inventario.buscar_producto(nombre)
            if producto:
                print(producto.mostrar_stock())
            else:
                print("❌ Producto no encontrado.")

        elif opcion == "5":
            print("👋 Saliendo del sistema. ¡Hasta luego!")
            break

        else:
            print("⚠️ Opción no válida. Intentá nuevamente.")


if __name__ == "__main__":
    menu()
