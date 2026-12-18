class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, precio: float, categoria: str) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = True

    def marcar_agotado(self) -> None:
        """Cambia la disponibilidad del producto a no disponible."""
        self.disponible = False

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} [{estado}]"