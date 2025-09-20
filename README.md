# 📚 eCommerce Libros – Patrones de Diseño (Singleton, Factory, Observer)

## 📌 Descripción del Proyecto
Este proyecto es una extensión del sistema de e-Commerce de libros. Su objetivo principal es demostrar el uso de **patrones de diseño de software** en Python para garantizar una arquitectura flexible, mantenible y escalable.  
Se han aplicado tres patrones clave:
- **Singleton**: Para asegurar una única instancia de configuración del sistema.
- **Factory**: Para simplificar la creación de diferentes tipos de entidades (productos y usuarios).
- **Observer**: Para gestionar eventos y notificaciones, como cambios de estado en pedidos o actualizaciones de inventario.

## 🛠️ Tecnologías Utilizadas
- **Lenguaje de programación**: Python 3.x  
- **IDE recomendado**: Visual Studio Code o PyCharm  
- **Sistema de control de versiones**: Git y GitHub  
- **Entorno virtual**: `venv` para la gestión de dependencias  
- **Capturas de ejecución**: Consola/terminal para visualizar las notificaciones y validaciones.

## ⚙️ Implementación de los Patrones
### 1️⃣ Singleton – Configuración del Sistema
Archivo: `configuracion_sistema.py`. Garantiza que solo exista **una única instancia** de la configuración del sistema.

### 2️⃣ Factory – Creación de Productos y Usuarios
Archivo: `fabrica_entidades.py`. Simplifica la creación de **productos digitales, productos físicos, clientes y administradores**.

### 3️⃣ Observer – Sistema de Notificaciones
Archivo: `observer.py`. Permite a múltiples componentes suscribirse a eventos y recibir notificaciones automáticamente.

## 📸 Capturas de la Aplicación
Incluye aquí tus propias imágenes en la carpeta `capturas` tras ejecutar el proyecto.

## 🚀 Cómo Ejecutar el Proyecto
1. Clona el repositorio y accede al directorio.
2. (Opcional) Crea un entorno virtual y actívalo.
3. Ejecuta `python main.py` para probar el funcionamiento.

## 🧩 Estructura del Proyecto
```
ecommerce_libros_patrones/
├── configuracion_sistema.py
├── fabrica_entidades.py
├── observer.py
├── productos.py
├── usuarios.py
├── main.py
└── README.md
```

## ⚠️ Desafíos y Soluciones
| Desafío | Solución |
|---------|----------|
| Evitar múltiples instancias del Singleton. | Uso de atributo de clase privado y método `get_instancia()`. |
| Simplificar creación de objetos. | Implementación de una clase Factory centralizada. |
| Gestionar notificaciones a múltiples observadores. | Uso del patrón Observer con métodos de suscripción y notificación. |

## 📄 Licencia
Distribuido bajo la licencia MIT.
