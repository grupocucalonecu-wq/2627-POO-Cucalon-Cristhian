def registrar_mascota():
    """Solicita los datos de una mascota por teclado y los retorna en un diccionario."""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    
    # Validación básica para asegurar que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad (en años): "))
            break
        except ValueError:
            print("Error: Por favor, ingrese un número válido para la edad.")
            
    # Se retorna la información agrupada en una estructura de datos simple
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }

def mostrar_informacion(mascota):
    """Recibe los datos de una mascota y los muestra de forma organizada en consola."""
    print("\n--- Información de la Mascota Registrada ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} año(s)")
    print("------------------------------------------")

def main():
    """Función principal que controla el flujo del programa tradicional."""
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (TRADICIONAL) ===")
    
    # Llamada a la función para capturar los datos
    datos_mascota = registrar_mascota()
    
    # Llamada a la función para imprimir los datos
    mostrar_informacion(datos_mascota)

# Punto de entrada del programa
if __name__ == "__main__":
    main()