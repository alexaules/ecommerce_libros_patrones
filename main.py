from configuracion_sistema import ConfiguracionSistema
from fabrica_entidades import FabricaEntidades
from observer import Sujeto, NotificacionUI, Inventario

# Singleton
config = ConfiguracionSistema.get_instancia({'db': 'mysql', 'ui_theme': 'dark'})

# Factory
libro = FabricaEntidades.crear_entidad('producto_fisico', id=1, nombre='Libro', precio=25, peso=0.7)

# Observer
pedido = Sujeto()
ui = NotificacionUI()
inv = Inventario()
pedido.suscribir(ui)
pedido.suscribir(inv)
pedido.notificar(f"Pedido para {libro.nombre} en estado 'Preparando'")
