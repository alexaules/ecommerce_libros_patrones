class Producto:
    def __init__(self, id, nombre, precio):
        self.id = id
        self.nombre = nombre
        self.precio = precio

class ProductoDigital(Producto):
    def __init__(self, id, nombre, precio, formato='PDF'):
        super().__init__(id, nombre, precio)
        self.formato = formato

class ProductoFisico(Producto):
    def __init__(self, id, nombre, precio, peso=0.0):
        super().__init__(id, nombre, precio)
        self.peso = peso
