"""Modulo de la clase Vendedor"""
from modelos.usuario import Usuario
from modelos.producto import Producto

class Vendedor(Usuario):
    """Usuario que vende: tiene un stock de productos."""
    def __init__(self, id_usuario, nombre_usuario, saldo=0.0, stock={}):
        super().__init__(id_usuario, nombre_usuario, saldo)
        self.stock = stock

    def rol(self):
        """Tipo de usuario."""
        return "vendedor"

    def agregar_stock(self, producto, cantidad):
        """Suma 'cantidad' unidades de 'producto' al stock del vendedor."""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que 0")
        llave = self._buscar_producto(self.stock, producto)
        if llave is None:
            self.stock[producto] = cantidad
        else:
            self.stock[llave] += cantidad

    def cambiar_precio(self, producto, nuevo_precio):
        """Cambia el precio de un producto que este vendedor vende."""
        if self._buscar_producto(self.stock, producto) is None:
            raise ValueError("Solo puedes cambiar el precio de tus productos")
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        producto.precio = float(nuevo_precio)

    def enviar_productos(self, pedido, cliente):
        """Envia un pedido {Producto: cantidad} a un cliente:
        revisa el stock, le cobra al cliente y descuenta las unidades."""     
        for producto, cantidad in pedido.items():
            llave = self._buscar_producto(self.stock, producto)
            if llave is None or self.stock[llave] < cantidad:
                raise ValueError(f"No hay stock suficiente de {producto.nombre}")

        total = 0.0

        for producto, cantidad in pedido.items():
            total += producto.precio * cantidad
        cliente.cuenta.transaccion(total, self.cuenta)

        for producto, cantidad in pedido.items():
            llave = self._buscar_producto(self.stock, producto)
            self.stock[llave] -= cantidad
            if self._buscar_producto(cliente.carrito, producto) is not None:
                cliente.remover_producto(producto, cantidad)

    def a_diccionario(self):
        """Datos del vendedor listos para guardar en JSON."""
        datos = super().a_diccionario()
        datos["stock"] = self._productos_a_ids(self.stock)
        return datos

    @classmethod
    def desde_diccionario(cls, datos):
        """Crea un Vendedor con la información almacenada en JSON."""
        vendedor = cls(
            datos["id"],
            datos["nombre_usuario"],
            datos["cuenta"]["saldo"]
        )

        vendedor.stock = [
            Producto.desde_diccionario(producto)
            for producto in datos.get("stock", [])
        ]

        return vendedor
