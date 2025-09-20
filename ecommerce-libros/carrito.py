from producto import Producto

class Carrito:
    """Carrito que mantiene una lista de items: {'producto': Producto, 'cantidad': int}."""
    def __init__(self):
        self.items = []
        self.total = 0.0

    def agregar_producto(self, producto: Producto, cantidad: int = 1):
        if cantidad <= 0:
            return
        # Si el producto ya existe en el carrito, sumamos la cantidad
        for item in self.items:
            if item['producto'].id == producto.id:
                item['cantidad'] += int(cantidad)
                self.calcular_total()
                return
        # Si no existe, lo añadimos
        self.items.append({'producto': producto, 'cantidad': int(cantidad)})
        self.calcular_total()

    def remover_producto(self, producto_id: int):
        self.items = [item for item in self.items if item['producto'].id != producto_id]
        self.calcular_total()

    def actualizar_cantidad(self, producto_id: int, cantidad: int):
        if cantidad <= 0:
            self.remover_producto(producto_id)
            return
        for item in self.items:
            if item['producto'].id == producto_id:
                item['cantidad'] = int(cantidad)
                break
        self.calcular_total()

    def calcular_total(self) -> float:
        self.total = sum(item['producto'].precio * item['cantidad'] for item in self.items)
        return self.total

    def vaciar(self):
        self.items = []
        self.calcular_total()

    def mostrar_carrito(self):
        if not self.items:
            print("Carrito vacío.")
            return
        print("\nCarrito de Compras:")
        for item in self.items:
            p = item['producto']
            c = item['cantidad']
            subtotal = p.precio * c
            print(f"- {p.nombre} x{c} -> ${subtotal:.2f}")
        print(f"Total: ${self.total:.2f}\n")
