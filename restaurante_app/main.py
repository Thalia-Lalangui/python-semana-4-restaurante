from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    # Crear el servicio principal del restaurante
    restaurante = Restaurante("Sabor Amazónico")

    # Crear productos y clientes
    plato_principal = Producto("P01", "Tilapia asada con patacones", 7.50, "Plato fuerte")
    bebida = Producto("B01", "Jugo natural de maracuyá", 2.25, "Bebida")

    cliente_1 = Cliente("2300112233", "Camila Vera", "0991112233")
    cliente_2 = Cliente("2300445566", "Mateo Andrade", "0994445566")

    # Registrar en el servicio
    restaurante.agregar_producto(plato_principal)
    restaurante.agregar_producto(bebida)
    restaurante.registrar_cliente(cliente_1)
    restaurante.registrar_cliente(cliente_2)

    # Probar operaciones y mostrar resumen en consola
    print(restaurante.asignar_pedido("2300112233", "P01"))
    print(restaurante.asignar_pedido("2300445566", "B01"))
    print()
    restaurante.mostrar_resumen()


if __name__ == "__main__":
    main()