"""Catálogo en memoria: la pieza que evita registros duplicados.

Mientras se recorren los tickets, cada entidad maestra (sucursal,
empleado, producto, método de pago) se guarda en un diccionario indexado por
su *clave natural*. Antes de generar un INSERT se consulta el diccionario:

* si la clave NO existe  -> es nueva: se registra y se generará su INSERT.
* si existe y es igual   -> ya insertada: se reutiliza (no se duplica).
* si existe y es DISTINTA -> conflicto (p. ej. el cajero 015 aparece como
  "Juan Pérez" en un ticket y "Ana Ruiz" en otro): el ticket se rechaza
  y se registra en el log. Esta es la validación de "IDs de cajero repetidas".

Funcionamiento en dos fases (como una transacción): primero
``buscar_conflictos`` sin tocar nada; solo si no hay conflictos se llama a
``incorporar``. Así un ticket rechazado nunca deja datos a medias.

Los diccionarios de Python conservan el orden de inserción, por lo que los
INSERT salen en el mismo orden en que aparecen los datos en los tickets.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .modelos import Empleado, Incidencia, Producto, Sucursal, Ticket

TOLERANCIA_PRECIO = Decimal("0.01")


def clave_producto(nombre: str) -> str:
    """Clave de producto insensible a mayúsculas y espacios.

    'Café Molido 250g' y 'CAFÉ  molido 250g' son el mismo producto.
    """
    return " ".join(nombre.split()).casefold()


@dataclass
class Catalogo:
    sucursales: dict[tuple[str, str], Sucursal] = field(default_factory=dict)
    empleados: dict[str, Empleado] = field(default_factory=dict)
    productos: dict[str, Producto] = field(default_factory=dict)
    metodos_pago: dict[str, str] = field(default_factory=dict)
    tickets: dict[str, str] = field(default_factory=dict)  # número -> archivo

    # ------------------------------------------------------------------ fase 1
    def buscar_conflictos(self, ticket: Ticket) -> list[str]:
        """Devuelve los motivos por los que el ticket NO puede cargarse."""
        conflictos: list[str] = []

        if ticket.numero in self.tickets:
            conflictos.append(f"ticket {ticket.numero} duplicado "
                              f"(ya cargado desde {self.tickets[ticket.numero]})")

        sucursal = self.sucursales.get(ticket.sucursal.clave)
        if sucursal and sucursal.telefono != ticket.sucursal.telefono:
            conflictos.append(f"la sucursal '{sucursal.direccion}' ya tiene el teléfono "
                              f"{sucursal.telefono}, no {ticket.sucursal.telefono}")

        empleado = self.empleados.get(ticket.empleado.codigo)
        if empleado and empleado != ticket.empleado:
            conflictos.append(f"ID de cajero repetido: el {empleado.codigo} ya es "
                              f"'{empleado.nombre_completo}', no "
                              f"'{ticket.empleado.nombre_completo}'")

        for linea in ticket.lineas:
            existente = self.productos.get(clave_producto(linea.producto.nombre))
            if existente and existente.unidad_medida != linea.producto.unidad_medida:
                conflictos.append(f"el producto '{existente.nombre}' ya existe con unidad "
                                  f"{existente.unidad_medida}, no {linea.producto.unidad_medida}")
        return conflictos

    # ------------------------------------------------------------------ fase 2
    def incorporar(self, ticket: Ticket) -> list[Incidencia]:
        """Registra las entidades nuevas del ticket y enlaza las existentes.

        Las líneas del ticket pasan a apuntar al producto *canónico* del
        catálogo (el primero que se vio), para que todos los INSERT usen
        exactamente el mismo nombre.
        Devuelve avisos no bloqueantes (p. ej. cambios de precio).
        """
        avisos: list[Incidencia] = []
        self.sucursales.setdefault(ticket.sucursal.clave, ticket.sucursal)
        self.empleados.setdefault(ticket.empleado.codigo, ticket.empleado)
        self.metodos_pago.setdefault(ticket.pago.metodo, ticket.pago.metodo)
        self.tickets[ticket.numero] = ticket.archivo

        for linea in ticket.lineas:
            clave = clave_producto(linea.producto.nombre)
            canonico = self.productos.setdefault(clave, linea.producto)
            diferencia = abs(canonico.precio_unitario - linea.precio_unitario)
            if diferencia > TOLERANCIA_PRECIO:
                avisos.append(Incidencia(
                    ticket.archivo, None,
                    f"'{canonico.nombre}' se vendió a {linea.precio_unitario} €/"
                    f"{canonico.unidad_medida.lower()} (precio de catálogo "
                    f"{canonico.precio_unitario}); se respeta el precio del ticket"))
            linea.producto = canonico
        return avisos
