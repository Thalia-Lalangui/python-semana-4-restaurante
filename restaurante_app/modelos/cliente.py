class Cliente:
    """Representa a una persona que realiza o consume pedidos en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str) -> None:
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos: list[str] = []

    def registrar_pedido(self, descripcion_pedido: str) -> None:
        """Agrega un pedido al historial del cliente."""
        self.pedidos.append(descripcion_pedido)

    def __str__(self) -> str:
        total_pedidos = len(self.pedidos)
        return f"Cliente: {self.nombre} (ID: {self.cedula}) | Tel: {self.telefono} | Pedidos: {total_pedidos}"