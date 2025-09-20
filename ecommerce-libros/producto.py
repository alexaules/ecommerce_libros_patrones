class Producto:
    """Clase que representa un producto (libro) del catálogo."""
    def __init__(self, id: int, nombre: str, descripcion: str, precio: float, stock: int):
        self._id = int(id)
        self._nombre = nombre
        self._descripcion = descripcion
        self._precio = float(precio)
        self._stock = int(stock)

    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor

    @property
    def descripcion(self):
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor):
        self._descripcion = valor

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        self._precio = float(valor)

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, valor):
        self._stock = int(valor)

    def __repr__(self):
        return f"Producto(id={self._id}, nombre='{self._nombre}', precio={self._precio}, stock={self._stock})"
