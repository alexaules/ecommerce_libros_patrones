from producto import Producto
from usuario import Usuario
from carrito import Carrito

def demo():
    # Crear productos
    p1 = Producto(1, 'Python para Principiantes', 'Un libro introductorio sobre Python.', 25.0, 10)
    p2 = Producto(2, 'Clean Code', 'Buenas prácticas de programación.', 40.0, 5)
    p3 = Producto(3, 'Arquitectura de Software', 'Patrones y buenas prácticas.', 30.0, 3)

    # Crear usuario
    u = Usuario(1, 'Hernan Alexis', 'hernan@example.com', 'mi_contraseña_segura')

    print('Usuario creado:', u)
    print('¿Contraseña correcta?', u.check_password('mi_contraseña_segura'))

    # Crear carrito y operaciones
    carrito = Carrito()
    carrito.agregar_producto(p1, 2)
    carrito.agregar_producto(p2, 1)
    carrito.mostrar_carrito()

    # Actualizar cantidades y eliminar
    carrito.actualizar_cantidad(1, 1)  # dejar 1 unidad del producto 1
    carrito.mostrar_carrito()

    carrito.remover_producto(2)  # eliminar Clean Code
    carrito.mostrar_carrito()

    # Vaciar carrito
    carrito.vaciar()
    carrito.mostrar_carrito()

if __name__ == '__main__':
    demo()
