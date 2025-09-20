from productos import ProductoDigital, ProductoFisico
from usuarios import Cliente, Administrador

class FabricaEntidades:
    @staticmethod
    def crear_entidad(tipo, **kwargs):
        if tipo == 'producto_digital':
            return ProductoDigital(**kwargs)
        elif tipo == 'producto_fisico':
            return ProductoFisico(**kwargs)
        elif tipo == 'cliente':
            return Cliente(**kwargs)
        elif tipo == 'administrador':
            return Administrador(**kwargs)
        else:
            raise ValueError(f"Tipo de entidad no reconocido: {tipo}")
