class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, cantidad: int, activo: bool):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.cantidad = cantidad
        self.activo = activo

    def __str__(self):
        estado = "Disponible" if self.activo else "No disponible"
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio} | Cantidad: {self.cantidad} | Estado: {estado}"