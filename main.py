"""
ECOMMERCE CLI - MÓDULO 4
Autor: Sebastián Valdés

Aplicación de consola que simula un ecommerce usando:
- Programación Orientada a Objetos
- Herencia
- Composición
- Manejo de excepciones
- Escritura en archivos
"""

from datetime import datetime


# ==================================================
# EXCEPCIONES PERSONALIZADAS
# ==================================================

class ProductoNoEncontradoError(Exception):
    """Se lanza cuando no se encuentra un producto por ID."""
    pass


class CantidadInvalidaError(Exception):
    """Se lanza cuando la cantidad ingresada no es válida."""
    pass


# ==================================================
# MODELOS PRINCIPALES
# ==================================================

class Producto:
    """
    Representa un producto individual del catálogo.
    """

    def __init__(self, id_producto, nombre, categoria, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        """Representación legible del producto."""
        return f"{self.id_producto} | {self.nombre} | {self.categoria} | ${self.precio}"


class Catalogo:
    """
    Representa el catálogo del sistema.
    Aplica COMPOSICIÓN: contiene múltiples objetos Producto.
    """

    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def listar_productos(self):
        if not self.productos:
            print("No hay productos en el catálogo.")
            return

        print("\n--- CATÁLOGO ---")
        for producto in self.productos:
            print(producto)

    def buscar_por_id(self, id_producto):
        for producto in self.productos:
            if producto.id_producto == id_producto:
                return producto

        # Si no se encuentra, lanzamos excepción personalizada
        raise ProductoNoEncontradoError("Producto no encontrado.")

    def eliminar_producto(self, id_producto):
        producto = self.buscar_por_id(id_producto)
        self.productos.remove(producto)

    def actualizar_producto(self, id_producto, nombre, categoria, precio):
        producto = self.buscar_por_id(id_producto)
        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio

    def guardar_en_archivo(self, nombre_archivo="catalogo.txt"):
        """
        Guarda el catálogo completo en un archivo de texto.
        """
        try:
            with open(nombre_archivo, "w", encoding="utf-8") as archivo:
                for producto in self.productos:
                    linea = f"{producto.id_producto},{producto.nombre},{producto.categoria},{producto.precio}\n"
                    archivo.write(linea)

            print("Catálogo guardado correctamente.")

        except IOError:
            print("Error al escribir el archivo del catálogo.")


class Carrito:
    """
    Representa el carrito del cliente.
    Aplica COMPOSICIÓN: contiene productos y cantidades.
    """

    def __init__(self):
        self.items = {}  # {producto: cantidad}

    def agregar_producto(self, producto, cantidad):
        if cantidad <= 0:
            raise CantidadInvalidaError("La cantidad debe ser mayor a 0.")

        if producto in self.items:
            self.items[producto] += cantidad
        else:
            self.items[producto] = cantidad

    def mostrar_carrito(self):
        if not self.items:
            print("El carrito está vacío.")
            return

        print("\n--- CARRITO ---")
        total = 0

        for producto, cantidad in self.items.items():
            subtotal = producto.precio * cantidad
            total += subtotal
            print(f"{producto.nombre} | Cantidad: {cantidad} | Subtotal: ${subtotal}")

        print(f"TOTAL A PAGAR: ${total}")

    def calcular_total(self):
        return sum(producto.precio * cantidad for producto, cantidad in self.items.items())

    def vaciar_carrito(self):
        self.items.clear()


# ==================================================
# JERARQUÍA DE USUARIOS (HERENCIA)
# ==================================================

class Usuario:
    """
    Clase base para los distintos tipos de usuario.
    """

    def __init__(self, nombre):
        self.nombre = nombre


class Admin(Usuario):
    """
    Usuario con permisos para gestionar el catálogo.
    """

    def menu(self, catalogo):
        while True:
            print("\n=== MENÚ ADMIN ===")
            print("1. Listar productos")
            print("2. Crear producto")
            print("3. Actualizar producto")
            print("4. Eliminar producto")
            print("5. Guardar catálogo")
            print("0. Salir")

            opcion = input("Seleccione opción: ")

            try:
                if opcion == "1":
                    catalogo.listar_productos()

                elif opcion == "2":
                    id_producto = input("ID: ")
                    nombre = input("Nombre: ")
                    categoria = input("Categoría: ")
                    precio = float(input("Precio: "))
                    producto = Producto(id_producto, nombre, categoria, precio)
                    catalogo.agregar_producto(producto)

                elif opcion == "3":
                    id_producto = input("ID a actualizar: ")
                    nombre = input("Nuevo nombre: ")
                    categoria = input("Nueva categoría: ")
                    precio = float(input("Nuevo precio: "))
                    catalogo.actualizar_producto(id_producto, nombre, categoria, precio)

                elif opcion == "4":
                    id_producto = input("ID a eliminar: ")
                    catalogo.eliminar_producto(id_producto)

                elif opcion == "5":
                    catalogo.guardar_en_archivo()

                elif opcion == "0":
                    break

                else:
                    print("Opción inválida.")

            except ProductoNoEncontradoError as e:
                print(e)
            except ValueError:
                print("Entrada inválida. Verifique los datos.")


class Cliente(Usuario):
    """
    Usuario que puede comprar productos.
    """

    def __init__(self, nombre):
        super().__init__(nombre)
        self.carrito = Carrito()

    def menu(self, catalogo):
        while True:
            print("\n=== MENÚ CLIENTE ===")
            print("1. Ver catálogo")
            print("2. Agregar al carrito")
            print("3. Ver carrito")
            print("4. Confirmar compra")
            print("0. Salir")

            opcion = input("Seleccione opción: ")

            try:
                if opcion == "1":
                    catalogo.listar_productos()

                elif opcion == "2":
                    id_producto = input("ID del producto: ")
                    cantidad = int(input("Cantidad: "))
                    producto = catalogo.buscar_por_id(id_producto)
                    self.carrito.agregar_producto(producto, cantidad)

                elif opcion == "3":
                    self.carrito.mostrar_carrito()

                elif opcion == "4":
                    total = self.carrito.calcular_total()

                    if total == 0:
                        print("No puede confirmar compra: carrito vacío.")
                    else:
                        self.registrar_compra(total)
                        self.carrito.vaciar_carrito()
                        print("Compra realizada con éxito.")

                elif opcion == "0":
                    break

                else:
                    print("Opción inválida.")

            except ProductoNoEncontradoError as e:
                print(e)
            except CantidadInvalidaError as e:
                print(e)
            except ValueError:
                print("Debe ingresar números válidos.")

    def registrar_compra(self, total):
        """
        Guarda la compra en un archivo de texto con fecha.
        """
        try:
            with open("ordenes.txt", "a", encoding="utf-8") as archivo:
                archivo.write(f"\nFecha: {datetime.now()}\n")

                for producto, cantidad in self.carrito.items.items():
                    archivo.write(f"{producto.nombre} - Cantidad: {cantidad}\n")

                archivo.write(f"TOTAL: ${total}\n")
                archivo.write("--------------------------\n")

        except IOError:
            print("Error al registrar la compra.")


# ==================================================
# CONTROLADOR PRINCIPAL
# ==================================================

class Aplicacion:
    """
    Clase principal que coordina la ejecución del sistema.
    """

    def __init__(self):
        self.catalogo = Catalogo()
        self._cargar_datos_iniciales()

    def _cargar_datos_iniciales(self):
        """Carga productos iniciales al iniciar el sistema."""
        self.catalogo.agregar_producto(Producto("1", "Polera Nike", "Ropa", 14990))
        self.catalogo.agregar_producto(Producto("2", "Zapatillas Adidas", "Calzado", 59990))
        self.catalogo.agregar_producto(Producto("3", "Gorro Puma", "Accesorios", 9990))

    def ejecutar(self):
        while True:
            print("\n=== ECOMMERCE CLI ===")
            print("1. Admin")
            print("2. Cliente")
            print("0. Salir")

            opcion = input("Seleccione rol: ")

            if opcion == "1":
                admin = Admin("Administrador")
                admin.menu(self.catalogo)

            elif opcion == "2":
                cliente = Cliente("Cliente")
                cliente.menu(self.catalogo)

            elif opcion == "0":
                print("Gracias por usar el sistema.")
                break

            else:
                print("Opción inválida.")


# ==================================================
# PUNTO DE ENTRADA
# ==================================================

if __name__ == "__main__":
    app = Aplicacion()
    app.ejecutar()
