class Usuario:
    def __init__(self, id, nombre, email):
        self.id = id
        self.nombre = nombre
        self.email = email

class Cliente(Usuario):
    def __init__(self, id, nombre, email):
        super().__init__(id, nombre, email)

class Administrador(Usuario):
    def __init__(self, id, nombre, email):
        super().__init__(id, nombre, email)
