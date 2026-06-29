from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante
restaurante = Restaurante("Restaurante Sabor Casero")

# Crear productos del restaurante
producto_1 = Producto("Arroz con pollo", "Plato fuerte", 3.50, 10, True)
producto_2 = Producto("Jugo de mora", "Bebida", 1.25, 20, True)

# Crear clientes registrados
cliente_1 = Cliente("Carolina Parreño", "2100000001", 28, True)
cliente_2 = Cliente("Ana López", "2100000002", 22, True)

# Agregar productos al restaurante
restaurante.agregar_producto(producto_1)
restaurante.agregar_producto(producto_2)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente_1)
restaurante.agregar_cliente(cliente_2)

# Mostrar información en consola
print("SISTEMA DE GESTIÓN DE RESTAURANTE")
print(f"Nombre del restaurante: {restaurante.nombre}")
print()

restaurante.mostrar_productos()
print()

restaurante.mostrar_clientes()