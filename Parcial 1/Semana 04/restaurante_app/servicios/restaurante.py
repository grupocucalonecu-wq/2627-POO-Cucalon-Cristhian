# servicios/restaurante.py

class Restaurante:
    """Clase de servicio que administra el catálogo de productos y los clientes."""

    def __init__(self, nombre: str, direccion: str):
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []  # Lista para almacenar objetos de tipo Producto
        self.clientes = []   # Lista para almacenar objetos de tipo Cliente

    def agregar_producto(self, producto):
        """Registra un nuevo producto en el menú del restaurante."""
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un nuevo cliente en el sistema."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Imprime en consola todos los productos registrados."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f" * {producto}")

    def mostrar_clientes(self):
        """Imprime en consola todos los clientes registrados."""
        print(f"\n--- CLIENTES REGISTRADOS ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f" * {cliente}")

    def __str__(self) -> str:
        return (
            f"Restaurante: {self.nombre} | Dirección: {self.direccion} "
            f"| Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )