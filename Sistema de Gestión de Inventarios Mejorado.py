import os  # Importa el módulo 'os' para interactuar con el sistema operativo (ej: verificar si un archivo existe).

class Inventario:
    """
    Clase para gestionar un inventario de productos, guardando la información en un archivo de texto.
    """
    def __init__(self, archivo_inventario="inventario.txt"):
        """
        Inicializa la instancia de la clase Inventario.

        ejemplo
            archivo_inventario (str): El nombre del archivo donde se guardará el inventario.
                                      Por defecto, es inventario.txt
        """
        self.archivo_inventario = archivo_inventario  # Guarda el nombre del archivo.
        self.inventario = {}  # Inicializa un diccionario vacío para almacenar los productos y sus cantidades.
        self.cargar_inventario()  # Llama al metodo para cargar el inventario desde el archivo.

    def cargar_inventario(self):
        """
        Carga el inventario desde el archivo especificado.
        Si el archivo no existe, muestra un mensaje indicando que se creará uno nuevo al guardar.
        Maneja excepciones en caso de que el archivo no se encuentre o no se pueda leer.
        """
        try:
            if os.path.exists(self.archivo_inventario):  # Verifica si el archivo existe.
                with open(self.archivo_inventario, "r") as archivo:  # Abre el archivo en modo lectura.
                    for linea in archivo:  # Itera sobre cada línea del archivo.
                        nombre, cantidad = linea.strip().split(",")  # Divide la línea en nombre y cantidad, eliminando espacios en blanco al inicio y al final.
                        self.inventario[nombre] = int(cantidad)  # Agrega el producto al diccionario 'inventario' con su cantidad (convertida a entero).
                print("Inventario cargado desde el archivo.")
            else:
                print("El archivo de inventario no existe. Se creará uno nuevo al guardar.")
        except FileNotFoundError:
            print("Error: Archivo de inventario no encontrado.")
        except PermissionError:
            print("Error: Permiso denegado para leer el archivo de inventario.")
        except Exception as e:
            print(f"Error inesperado al cargar el inventario: {e}")

    def guardar_inventario(self):
        """
        Guarda el inventario actual en el archivo especificado.
        Maneja excepciones en caso de que no se pueda escribir en el archivo.
        """
        try:
            with open(self.archivo_inventario, "w") as archivo:  # Abre el archivo en modo escritura (sobrescribe el contenido existente).
                for nombre, cantidad in self.inventario.items():  # Itera sobre cada producto en el diccionario 'inventario'.
                    archivo.write(f"{nombre},{cantidad}\n")  # Escribe el nombre y la cantidad del producto en una nueva línea, separados por una coma.
            print("Inventario guardado en el archivo.")
        except PermissionError:
            print("Error: Permiso denegado para escribir en el archivo de inventario.")
        except Exception as e:
            print(f"Error inesperado al guardar el inventario: {e}")

    def agregar_producto(self, nombre, cantidad):
        """
        Agrega un nuevo producto al inventario.

        ejemplo:
            nombre (str): El nombre del producto a agregar.
            cantidad (int): La cantidad del producto a agregar.
        """
        if nombre in self.inventario:  # Verifica si el producto ya existe en el inventario.
            print("Error: El producto ya existe en el inventario. Use actualizar_producto para modificar la cantidad.")
            return  # Sale de la función si el producto ya existe.
        self.inventario[nombre] = cantidad  # Agrega el producto al diccionario 'inventario'.
        self.guardar_inventario()  # Guarda el inventario actualizado en el archivo.
        print(f"Producto '{nombre}' agregado al inventario.")

    def actualizar_producto(self, nombre, nueva_cantidad):
        """
        Actualiza la cantidad de un producto existente en el inventario.

        ejemplo:
            nombre (str): El nombre del producto a actualizar.
            nueva_cantidad (int): La nueva cantidad del producto.
        """
        if nombre not in self.inventario:  # Verifica si el producto existe en el inventario.
            print("Error: El producto no existe en el inventario. Use agregar_producto para añadirlo.")
            return  # Sale de la función si el producto no existe.
        self.inventario[nombre] = nueva_cantidad  # Actualiza la cantidad del producto en el diccionario 'inventario'.
        self.guardar_inventario()  # Guarda el inventario actualizado en el archivo.
        print(f"Producto '{nombre}' actualizado en el inventario.")

    def eliminar_producto(self, nombre):
        """
        Elimina un producto del inventario.

        ejemplo:
            nombre (str): El nombre del producto a eliminar.
        """
        if nombre not in self.inventario:  # Verifica si el producto existe en el inventario.
            print("Error: El producto no existe en el inventario.")
            return  # Sale de la función si el producto no existe.
        del self.inventario[nombre]  # Elimina el producto del diccionario 'inventario'.
        self.guardar_inventario()  # Guarda el inventario actualizado en el archivo.
        print(f"Producto '{nombre}' eliminado del inventario.")

    def mostrar_inventario(self):
        """
        Muestra el inventario actual en la consola.
        """
        if not self.inventario:  # Verifica si el inventario está vacío.
            print("El inventario está vacío.")
            return  # Sale de la función si el inventario está vacío.
        print("Inventario:")
        for nombre, cantidad in self.inventario.items():  # Itera sobre cada producto en el diccionario 'inventario'.
            print(f"- {nombre}: {cantidad}")  # Imprime el nombre y la cantidad de cada producto.

def menu():
    """
    Función que muestra el menú principal y permite al usuario interactuar con el inventario.
    """
    inventario = Inventario()  # Crea una instancia de la clase Inventario.
    while True:  # Bucle principal del menú.
        print("\n--- Menú de Inventario ---")
        print("1. añadir producto")
        print("2. Actualizar producto")
        print("3. Eliminar producto")
        print("4. Mostrar inventario")
        print("5. Abandonar")

        opcion = input("elija una opción: ")  # Pide al usuario que elija una opción.

        if opcion == "1":
            nombre = input("Nombre del producto: ")  # Pide el nombre del producto a agregar.
            cantidad = int(input("Cantidad: "))  # Pide la cantidad del producto a agregar.
            inventario.agregar_producto(nombre, cantidad)  # Llama al metodo para agregar el profucto al inventario
        elif opcion == "2":
            nombre = input("Nombre del producto a actualizar: ")  # Pide el nombre del producto a actualizar.
            nueva_cantidad = int(input("Nueva cantidad: "))  # Pide la nueva cantidad del producto.
            inventario.actualizar_producto(nombre, nueva_cantidad)  # Llama al metodo para realizar elproducto del inventario
        elif opcion == "3":
            nombre = input("Nombre del producto a eliminar: ")  # Pide el nombre del producto a eliminar.
            inventario.eliminar_producto(nombre)  # Llama almetodo para eliminar el producto del inventario.
        elif opcion == "4":
            inventario.mostrar_inventario()  # Llama almetodo para mostrar el inventario.
        elif opcion == "5":
            print("Saliendo del programa.")
            break  # Sale del bucle y finaliza el programa.
        else:
            print("Opción inválida. Intente de nuevo.")  # Muestra un mensaje de error si la opción ingresada no es válida.

if __name__ == "__main__":
    menu()  # Llama a la función 'menu' si el script se ejecuta directamente.