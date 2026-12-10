class Mascota:
    """Clase que representa a una mascota dentro del sistema."""
    
    def __init__(self, nombre, especie, edad):
        """Constructor que inicializa los atributos principales de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método para imprimir de forma organizada los atributos del objeto."""
        print("\n--- Ficha de la Mascota ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print("---------------------------")

    def hacer_sonido(self):
        """Método que simula el sonido característico según la especie de la mascota."""
        especie_lower = self.especie.lower()
        
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        elif especie_lower in ["ave", "pájaro", "pajaro", "loro"]:
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} hace un sonido característico de un(a) {self.especie}.")