"""Modulo de la clase Cliente"""
from modelos.usuario import Usuario
from modelos.producto import Producto

class Cliente(Usuario):
    """Usuario que compra: tiene una direccion y un carrito."""

    def __init__(self, id_usuario, nombre_usuario, direccion, saldo=0.0, carrito=None):
        super().__init__(id_usuario, nombre_usuario, saldo)
        self.direccion = direccion
        self.carrito = carrito if carrito is not None else {}

    def rol(self):
        """Tipo de usuario."""
        return "cliente"

    def agregar_producto(self, producto, cantidad):
        """Agrega 'cantidad' unidades de 'producto' al carrito."""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0")
        llave = self._buscar_producto(self.carrito, producto)
        if llave is None:
            self.carrito[producto] = cantidad
        else:
            self.carrito[llave] += cantidad

    def remover_producto(self, producto, cantidad):
        """Quita 'cantidad' unidades de 'producto' del carrito."""
        llave = self._buscar_producto(self.carrito, producto)
        if llave is None:
            raise ValueError("Ese producto no esta en el carrito")
        self.carrito[llave] -= cantidad
        if self.carrito[llave] <= 0:
            del self.carrito[llave]

    def calcular_costo_carrito(self):
        """Suma precio x cantidad de todo lo que hay en el carrito."""
        total = 0.0
        for producto, cantidad in self.carrito.items():
            total += producto.precio * cantidad
        return total

    def a_diccionario(self):
        """Datos del cliente listos para guardar en JSON."""
        datos = super().a_diccionario()
        datos["direccion"] = self.direccion
        datos["carrito"] = self._productos_a_ids(self.carrito)
        return datos

    @classmethod
    def desde_diccionario(cls, datos, productos):
        cliente = cls(
            datos["id"],
            datos["nombre_usuario"],
            datos["direccion"],
            datos["cuenta"]["saldo"]
        )

        cliente.carrito = cls._ids_a_productos(
            datos.get("carrito", {}),
            productos
        )

        return cliente
