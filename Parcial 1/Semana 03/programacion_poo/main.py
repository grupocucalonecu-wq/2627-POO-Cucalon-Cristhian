from mascota import Mascota

def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")
    
    # Creación (instanciación) de al menos dos objetos de la clase Mascota
    mascota_1 = Mascota("Max", "Perro", 4)
    mascota_2 = Mascota("Luna", "Gato", 2)
    mascota_3 = Mascota("Piolín", "Ave", 1)
    
    # Guardamos los objetos en una lista para iterar sobre ellos fácilmente
    lista_mascotas = [mascota_1, mascota_2, mascota_3]
    
    # Ejecución de los métodos definidos para cada objeto
    for mascota in lista_mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()

# Punto de entrada del programa
if __name__ == "__main__":
    main()