class Sujeto:
    def __init__(self):
        self._observadores = []

    def suscribir(self, observador):
        self._observadores.append(observador)

    def desuscribir(self, observador):
        self._observadores.remove(observador)

    def notificar(self, evento):
        for obs in self._observadores:
            obs.actualizar(evento)

class Observador:
    def actualizar(self, evento):
        raise NotImplementedError

class NotificacionUI(Observador):
    def actualizar(self, evento):
        print(f"[UI] Notificación recibida: {evento}")

class Inventario(Observador):
    def actualizar(self, evento):
        print(f"[Inventario] Procesando cambio: {evento}")
