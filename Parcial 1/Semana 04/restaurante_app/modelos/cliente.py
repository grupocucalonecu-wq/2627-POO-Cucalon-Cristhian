# modelos/cliente.py

class Cliente:
    """Representa a un cliente registrado en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        # Atributos básicos del cliente
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        # Representación legible del cliente como texto
        return f"{self.nombre} (CI: {self.cedula}) - Tel: {self.telefono}"