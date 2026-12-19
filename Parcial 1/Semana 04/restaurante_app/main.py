# main.py

# Importación de las clases desde sus respectivos módulos
from modelos.product import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el servicio principal (el restaurante)
    mi_restaurante = Restaurante("Sabor Orense", "Av. 25 de Junio, Machala")

    # 2. Crear objetos de tipo Producto
    plato1 = Producto("P01", "Encebollado Mixto", "Plato fuerte", 5.50)
    plato2 = Producto("P02", "Ceviche de Camarón", "Plato fuerte", 7.00)
    bebida1 = Producto("B01", "Jugo de Naranjilla", "Bebida", 1.75)

    # Demostración de método propio de Producto (marcar uno como agotado)
    plato2.cambiar_disponibilidad(False)

    # 3. Agregar los productos al servicio Restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    # 4. Crear objetos de tipo Cliente
    cliente1 = Cliente("0706755550", "Cristhian Cucalon", "0991234567")
    cliente2 = Cliente("0706987654", "María Fernanda López", "0987654321")

    # 5. Registrar los clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # 6. Mostrar la información registrada en consola de forma organizada
    print("=" * 55)
    print(mi_restaurante)
    print("=" * 55)

    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()