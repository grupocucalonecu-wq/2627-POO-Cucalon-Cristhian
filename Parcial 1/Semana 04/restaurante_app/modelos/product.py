# modelos/producto.py

class Producto:
    """Representa un plato, bebida o producto del menú del restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        # Atributos de instancia inicializados en el constructor
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True

    def cambiar_disponibilidad(self, estado: bool):
        """Permite activar o desactivar la disponibilidad del producto."""
        self.disponible = estado

    def __str__(self) -> str:
        # Representación legible del objeto como texto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"