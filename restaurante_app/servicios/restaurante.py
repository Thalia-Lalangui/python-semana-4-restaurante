from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Administra los productos, clientes y registros básicos de pedidos."""

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.productos: dict[str, Producto] = {}
        self.clientes: dict[str, Cliente] = {}

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un producto en el catálogo del restaurante."""
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente: Cliente) -> None:
        """Registra un cliente en el sistema."""
        self.clientes[cliente.cedula] = cliente

    def asignar_pedido(self, cedula_cliente: str, codigo_producto: str) -> str:
        """Asocia un producto disponible a un cliente registrado."""
        cliente = self.clientes.get(cedula_cliente)
        producto = self.productos.get(codigo_producto)

        if cliente is None or producto is None:
            return "No se pudo registrar el pedido: verifique cliente o producto."
        if not producto.disponible:
            return f"El producto '{producto.nombre}' está agotado."

        cliente.registrar_pedido(f"{producto.nombre} (${producto.precio:.2f})")
        return f"Pedido registrado para {cliente.nombre}: {producto.nombre}."

    def mostrar_resumen(self) -> None:
        """Imprime de forma organizada los productos y clientes registrados."""
        print(f"=== Sistema de Gestión: {self.nombre} ===")
        print("\nProductos registrados:")
        for producto in self.productos.values():
            print(f"  - {producto}")

        print("\nClientes registrados:")
        for cliente in self.clientes.values():
            print(f"  - {cliente}")
            for pedido in cliente.pedidos:
                print(f"      * Pedido: {pedido}")