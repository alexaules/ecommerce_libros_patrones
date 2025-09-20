import hashlib

class Usuario:
    """Clase Usuario con hashing de contraseña (SHA-256) simple para demostración."""
    def __init__(self, id: int, nombre: str, email: str, password: str, rol: str = 'CLIENTE'):
        self.id = int(id)
        self.nombre = nombre
        self.email = email
        self._password_hash = self._hash_password(password)
        self.rol = rol

    def _hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def check_password(self, password: str) -> bool:
        return self._password_hash == hashlib.sha256(password.encode('utf-8')).hexdigest()

    def set_password(self, new_password: str):
        self._password_hash = self._hash_password(new_password)

    def __repr__(self):
        return f"Usuario(id={self.id}, nombre='{self.nombre}', email='{self.email}', rol='{self.rol}')"

    def __del__(self):
        # Destructor opcional — se usa solo para ilustrar
        try:
            print(f"Destructor: Usuario '{self.nombre}' eliminado de memoria.")
        except Exception:
            pass
