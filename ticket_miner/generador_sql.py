"""Generación del fichero InsertUnderlineTicket.sql.

Decisiones de diseño:

* **Sin IDs fijos.** Las claves primarias son AUTO_INCREMENT y las FK se
  resuelven con subconsultas por *clave natural*
  (``SELECT id_empleado FROM empleado WHERE codigo = '015'``). Así el script
  funciona aunque la BD ya tenga datos de cargas anteriores.
* **Doble barrera contra duplicados.**
  1. En Python (``Catalogo``): cada maestro se escribe UNA sola vez.
  2. En SQL: ``INSERT ... SELECT ... WHERE NOT EXISTS`` (el "IF NOT EXISTS"),
     de modo que ejecutar el fichero dos veces no duplica nada.
* **Optimizado.** Las líneas de cada ticket van en un único INSERT de varias
  filas, y todo el fichero va dentro de una transacción (si algo falla,
  ROLLBACK y la BD queda como estaba).
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Iterable, TextIO

from .catalogo import Catalogo
from .modelos import Ticket

NOMBRE_BD = "supermercado_tickets"
LINEA_SEPARADORA = "-- " + "-" * 66 + "\n"


# ---------------------------------------------------------------------------
# Utilidades de formato
# ---------------------------------------------------------------------------
def sql_valor(valor: object) -> str:
    """Convierte un valor de Python en un literal SQL seguro.

    Las cadenas se escapan (comilla simple y barra invertida) para que un
    nombre como "O'Brien" no rompa la sentencia ni permita inyección SQL.
    """
    if valor is None:
        return "NULL"
    if isinstance(valor, Decimal | int):
        return str(valor)
    if isinstance(valor, datetime):
        return f"'{valor:%Y-%m-%d %H:%M:%S}'"
    texto = str(valor).replace("\\", "\\\\").replace("'", "''")
    return f"'{texto}'"


def _condicion_sql(clave: dict[str, object]) -> str:
    """``col1 = 'x' AND col2 = 'y'`` a partir de un diccionario columna -> valor."""
    return " AND ".join(f"{columna} = {sql_valor(valor)}" for columna, valor in clave.items())


def insert_si_no_existe(tabla: str, columnas: dict[str, object],
                        clave: dict[str, object], crudo: Iterable[str] = ()) -> str:
    """Construye ``INSERT INTO t (...) SELECT ... WHERE NOT EXISTS (...)``.

    * ``columnas``: columna -> valor Python (se convierte con ``sql_valor``).
      Las columnas listadas en ``crudo`` se copian tal cual (subconsultas).
    * ``clave``: columnas que identifican el registro para el NOT EXISTS.
    """
    crudo = set(crudo)
    valores = [valor if columna in crudo else sql_valor(valor)
               for columna, valor in columnas.items()]
    return (f"INSERT INTO {tabla} ({', '.join(columnas)})\n"
            f"SELECT {', '.join(valores)} FROM DUAL\n"
            f"WHERE NOT EXISTS (SELECT 1 FROM {tabla} WHERE {_condicion_sql(clave)});\n")


def id_por_clave(tabla: str, columna_id: str, **clave: object) -> str:
    """Subconsulta que obtiene el ID de un registro por su clave natural."""
    return f"(SELECT {columna_id} FROM {tabla} WHERE {_condicion_sql(clave)})"


# ---------------------------------------------------------------------------
# Secciones del fichero (una función por tabla)
# ---------------------------------------------------------------------------
def escribir_cabecera(salida: TextIO, origen: str, n_tickets: int) -> None:
    salida.write("-- ==================================================================\n"
                 "--  InsertUnderlineTicket.sql\n"
                 "--  Generado automáticamente por build_insert_from_tickets.py\n"
                 f"--  Fecha de generación : {datetime.now():%Y-%m-%d %H:%M:%S}\n"
                 f"--  Carpeta de origen   : {origen}\n"
                 f"--  Tickets incluidos   : {n_tickets}\n"
                 "--  Requisito: ejecutar antes sql/ddl.sql\n"
                 "-- ==================================================================\n\n"
                 "SET NAMES utf8mb4;\n"
                 f"USE {NOMBRE_BD};\n\n"
                 "START TRANSACTION;\n\n")


def _escribir_sucursales(salida: TextIO, catalogo: Catalogo) -> None:
    salida.write(f"{LINEA_SEPARADORA}-- SUCURSAL\n{LINEA_SEPARADORA}")
    for sucursal in catalogo.sucursales.values():
        salida.write(insert_si_no_existe(
            "sucursal",
            {"direccion": sucursal.direccion, "ciudad": sucursal.ciudad,
             "telefono": sucursal.telefono},
            {"direccion": sucursal.direccion, "ciudad": sucursal.ciudad}))


def _escribir_empleados(salida: TextIO, catalogo: Catalogo) -> None:
    salida.write(f"\n-- EMPLEADO ({len(catalogo.empleados)} cajeros distintos)\n")
    for empleado in catalogo.empleados.values():
        salida.write(insert_si_no_existe(
            "empleado",
            {"codigo": empleado.codigo, "nombre": empleado.nombre,
             "apellidos": empleado.apellidos},
            {"codigo": empleado.codigo}))


def _escribir_productos(salida: TextIO, catalogo: Catalogo) -> None:
    salida.write(f"\n-- PRODUCTO ({len(catalogo.productos)} productos distintos)\n")
    for producto in catalogo.productos.values():
        salida.write(insert_si_no_existe(
            "producto",
            {"nombre": producto.nombre, "unidad_medida": producto.unidad_medida,
             "precio_unitario": producto.precio_unitario},
            {"nombre": producto.nombre}))


def _escribir_metodos_pago(salida: TextIO, catalogo: Catalogo) -> None:
    salida.write("\n-- METODO_PAGO\n")
    for metodo in catalogo.metodos_pago.values():
        salida.write(insert_si_no_existe("metodo_pago", {"nombre": metodo}, {"nombre": metodo}))
    salida.write("\n")


def escribir_maestros(salida: TextIO, catalogo: Catalogo) -> None:
    """Sucursal, empleado, producto y método de pago (sin duplicados).

    El orden importa: cada tabla solo referencia a las anteriores.
    """
    _escribir_sucursales(salida, catalogo)
    _escribir_empleados(salida, catalogo)
    _escribir_productos(salida, catalogo)
    _escribir_metodos_pago(salida, catalogo)


def _escribir_cabecera_ticket(salida: TextIO, ticket: Ticket) -> None:
    salida.write(f"{LINEA_SEPARADORA}"
                 f"-- Ticket {ticket.numero}  ({ticket.archivo})  ·  "
                 f"{len(ticket.lineas)} líneas  ·  {ticket.total} €\n"
                 f"{LINEA_SEPARADORA}")
    id_sucursal = id_por_clave("sucursal", "id_sucursal", direccion=ticket.sucursal.direccion,
                               ciudad=ticket.sucursal.ciudad)
    id_empleado = id_por_clave("empleado", "id_empleado", codigo=ticket.empleado.codigo)
    salida.write(insert_si_no_existe(
        "ticket",
        {"numero": ticket.numero, "fecha_hora": ticket.fecha_hora, "id_sucursal": id_sucursal,
         "id_empleado": id_empleado, "subtotal": ticket.subtotal,
         "iva_porcentaje": ticket.iva_porcentaje, "iva_importe": ticket.iva_importe,
         "total": ticket.total},
        {"numero": ticket.numero},
        crudo=["id_sucursal", "id_empleado"]))
    # Variable de sesión: el id del ticket se calcula una vez y se reutiliza.
    id_ticket = id_por_clave("ticket", "id_ticket", numero=ticket.numero)
    salida.write(f"SET @id_ticket = {id_ticket};\n")


def _escribir_lineas(salida: TextIO, ticket: Ticket) -> None:
    """Todas las líneas en un único INSERT multi-fila. INSERT IGNORE solo
    ignora las filas cuya PK (id_ticket, num_linea) ya exista, es decir, si el
    fichero se ejecuta por segunda vez."""
    filas = []
    for linea in ticket.lineas:
        id_producto = id_por_clave("producto", "id_producto", nombre=linea.producto.nombre)
        filas.append(f"    (@id_ticket, {linea.num_linea}, {id_producto}, "
                     f"{linea.cantidad}, {linea.precio_unitario}, {linea.importe})")
    salida.write("INSERT IGNORE INTO ticket_linea "
                 "(id_ticket, num_linea, id_producto, cantidad, precio_unitario, importe) "
                 "VALUES\n")
    salida.write(",\n".join(filas) + ";\n")


def _escribir_pago(salida: TextIO, ticket: Ticket) -> None:
    id_metodo = id_por_clave("metodo_pago", "id_metodo_pago", nombre=ticket.pago.metodo)
    salida.write("INSERT IGNORE INTO pago (id_ticket, id_metodo_pago, importe, autorizacion) "
                 f"VALUES (@id_ticket, {id_metodo}, {ticket.pago.importe}, "
                 f"{sql_valor(ticket.pago.autorizacion)});\n\n")


def escribir_ticket(salida: TextIO, ticket: Ticket) -> None:
    """Cabecera del ticket + todas sus líneas (un INSERT) + su pago."""
    _escribir_cabecera_ticket(salida, ticket)
    _escribir_lineas(salida, ticket)
    _escribir_pago(salida, ticket)


def generar_sql(ruta_salida: Path, catalogo: Catalogo, tickets: list[Ticket],
                origen: str) -> None:
    """Escribe el fichero completo. Se escribe primero a un .tmp y luego se
    renombra: si el proceso se corta, nunca queda un .sql a medias."""
    temporal = ruta_salida.with_suffix(ruta_salida.suffix + ".tmp")
    with temporal.open("w", encoding="utf-8", newline="\n") as salida:
        escribir_cabecera(salida, origen, len(tickets))
        escribir_maestros(salida, catalogo)
        for ticket in tickets:
            escribir_ticket(salida, ticket)
        salida.write("COMMIT;\n")
    temporal.replace(ruta_salida)
