class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("PRODUCTOS DEL RESTAURANTE")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("CLIENTES REGISTRADOS")
        for cliente in self.clientes:
            print(cliente)