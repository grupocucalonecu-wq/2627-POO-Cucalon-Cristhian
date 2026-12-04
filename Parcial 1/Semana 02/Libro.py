class Libro:
    # Constructor: define los atributos iniciales del objeto
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True  # Por defecto, el libro está disponible

    # Método 1: Muestra los detalles del libro
    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.paginas} | Estado: {estado}")

    # Método 2: Cambia el estado del libro a prestado
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Has tomado prestado el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' no está disponible en este momento.")

    # Método 3: Cambia el estado del libro a disponible nuevamente
    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"Has devuelto el libro '{self.titulo}'. ¡Gracias!")
        else:
            print(f"El libro '{self.titulo}' ya se encontraba en la biblioteca.")


# --- Ejecución del programa ---
if __name__ == "__main__":
    # Creación de al menos dos objetos diferentes a partir de la clase Libro
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro2 = Libro("1984", "George Orwell", 328)

    # Verificar el funcionamiento de los métodos
    print("--- Estado inicial ---")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    print("\n--- Operaciones ---")
    libro1.prestar()
    libro1.prestar()  # Intento de volver a prestar el mismo libro
    libro2.prestar()
    libro1.devolver()

    print("\n--- Estado final ---")
    libro1.mostrar_informacion()
    libro2.mostrar_informacion()