"""Modulo de persistencia: guarda y carga objetos en archivos JSON (carpeta datos/)"""

import json
import os

CARPETA = "datos"

def guardar(nombre_archivo: str, objetos: list) -> None:
    """Guarda una lista de objetos en datos/<nombre_archivo>."""
    os.makedirs(CARPETA, exist_ok=True)
    with open(os.path.join(CARPETA, nombre_archivo), "w", encoding="utf-8") as archivo:
        json.dump([objeto.a_diccionario() for objeto in objetos], archivo,
            indent=4, ensure_ascii=False)

def cargar(nombre_archivo: str, clase, productos=None) -> list:
    """Lee datos/<nombre_archivo> y devuelve una lista de objetos de esa clase.
    Clientes y Vendedores necesitan la lista de productos para armar carrito/stock."""
    ruta = os.path.join(CARPETA, nombre_archivo)
    if not os.path.exists(ruta):
        return []
    with open(ruta, "r", encoding="utf-8") as archivo:
        filas = json.load(archivo)
    if productos is None:
        return [clase.desde_diccionario(fila) for fila in filas]
    return [clase.desde_diccionario(fila, productos) for fila in filas]
