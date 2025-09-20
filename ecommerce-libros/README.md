# E-Commerce de Libros (Proyecto Académico)

Este repositorio contiene una implementación básica, modular y educativa de un sistema de **e-commerce** para la venta de libros usando **Programación Orientada a Objetos (POO)** en Python.

## Contenido del repositorio
- `producto.py` — Clase Producto (id, nombre, descripción, precio, stock).
- `usuario.py` — Clase Usuario (id, nombre, email, contraseña con hash SHA-256).
- `carrito.py` — Clase Carrito (añadir, eliminar, actualizar cantidad, calcular total).
- `main.py` — Script de demostración que crea objetos y muestra el flujo básico.
- `README.md` — Documentación (este archivo).

## Tecnologías utilizadas
- Python 3.8+ (se recomienda 3.10 o 3.12).
- Visual Studio Code (IDE recomendado).
- Git y GitHub para control de versiones.

## Cómo ejecutar (local)
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/e-commerce-libros.git
   cd e-commerce-libros
   ```
2. (Opcional) Crear y activar un entorno virtual:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```
3. Ejecutar el demo:
   ```bash
   python main.py
   ```

## Capturas / Pruebas
Ejecuta `python main.py` en la terminal de VS Code y toma capturas de la consola mostrando:
- Creación de usuario y verificación de contraseña.
- Añadido de productos al carrito.
- Actualización y eliminación de productos.
- Resultado final (carrito vacío).

## Desafíos enfrentados y soluciones
- **Cálculo del total:** implementar `calcular_total()` se llamó siempre que cambió el carrito para evitar inconsistencias.
- **Seguridad en contraseñas:** se aplicó hashing SHA-256 en `usuario.py` para no almacenar contraseñas en texto plano.
- **Modularidad:** separar cada clase en su módulo (`producto.py`, `usuario.py`, `carrito.py`) para mejorar mantenibilidad.

## Buenas prácticas / siguientes pasos
- Integrar una base de datos relacional (MySQL/PostgreSQL) para persistencia.
- Añadir gestión de stock real (disminuir stock al confirmar pedido).
- Integrar pruebas unitarias (pytest).
- Implementar autenticación segura y gestión de sesiones.

## Licencia
Proyecto académico — libre para uso educativo.
