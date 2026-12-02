"""Modulo de la clase Producto"""

class Producto:
    """Algo que se vende en la tienda."""

    def __init__(self, id_producto: str, nombre: str, precio: float):
        self.id = id_producto
        self.nombre = nombre
        self.precio = float(precio)

    def a_diccionario(self) -> dict:
        """Datos del producto listos para guardar en JSON."""
        return {"id": self.id, "nombre": self.nombre, "precio": self.precio}

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Producto":
        """Crea un Producto con lo guardado en JSON."""
        return cls(datos["id"], datos["nombre"], datos["precio"])
