"""Orquesta el proceso ETL completo sobre una carpeta de tickets.

Extract   -> ``listar_tickets`` + ``parser.parsear_ticket``
Transform -> validación + ``Catalogo`` (deduplicación y conflictos)
Load      -> ``generador_sql.generar_sql`` (fichero .sql)

No imprime nada por pantalla: informa mediante ``logging`` y devuelve un
``Resumen``. Así la misma lógica serviría para una GUI o una API.
"""

from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

from .catalogo import Catalogo
from .generador_sql import generar_sql
from .modelos import Incidencia, Nivel, Ticket, TicketInvalido
from .parser import parsear_ticket

log = logging.getLogger("ticket_miner")


@dataclass
class Resumen:
    archivos: int = 0
    cargados: list[Ticket] = field(default_factory=list)
    rechazados: dict[str, str] = field(default_factory=dict)  # archivo -> motivo
    incidencias: list[Incidencia] = field(default_factory=list)
    catalogo: Catalogo = field(default_factory=Catalogo)

    @property
    def lineas_descartadas(self) -> int:
        return sum(1 for incidencia in self.incidencias if incidencia.descarta_linea)


def _orden_natural(ruta: Path) -> list[object]:
    """factura_2.txt va antes que factura_10.txt (orden 'humano')."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", ruta.name)]


def listar_tickets(carpeta: Path) -> list[Path]:
    """Todos los .txt (también .TXT) de la carpeta, en orden natural."""
    return sorted((p for p in carpeta.iterdir()
                   if p.is_file() and p.suffix.lower() == ".txt"), key=_orden_natural)


def _registrar(incidencia: Incidencia) -> None:
    nivel = logging.ERROR if incidencia.nivel is Nivel.ERROR else logging.WARNING
    log.log(nivel, "%s", incidencia)


def _rechazar(resumen: Resumen, archivo: str, motivo: str, num_linea: int | None = None) -> None:
    """Anota un ticket como rechazado (en el resumen y en el log)."""
    donde = f"{archivo}:{num_linea}" if num_linea else archivo
    resumen.rechazados[archivo] = motivo
    log.error("%s | TICKET RECHAZADO -> %s", donde, motivo)


def _procesar_ticket(ruta: Path, resumen: Resumen, estricto: bool) -> None:
    """Parsea un ticket y lo incorpora al resumen, o lo rechaza con su motivo."""
    try:
        ticket = parsear_ticket(ruta, estricto=estricto)
    except TicketInvalido as exc:
        _rechazar(resumen, ruta.name, exc.motivo, exc.num_linea)
        return
    except OSError as exc:  # permisos, fichero bloqueado...
        _rechazar(resumen, ruta.name, f"no se pudo leer: {exc}")
        return

    conflictos = resumen.catalogo.buscar_conflictos(ticket)
    if conflictos:
        _rechazar(resumen, ruta.name, "; ".join(conflictos))
        return

    ticket.incidencias.extend(resumen.catalogo.incorporar(ticket))
    for incidencia in ticket.incidencias:
        _registrar(incidencia)
    resumen.incidencias.extend(ticket.incidencias)
    resumen.cargados.append(ticket)
    log.debug("%s | OK ticket %s (%d líneas, %s €)", ruta.name, ticket.numero,
              len(ticket.lineas), ticket.total)


def procesar_carpeta(carpeta: Path, salida: Path, estricto: bool = False) -> Resumen:
    """Procesa todos los tickets de ``carpeta`` y genera ``salida``.

    Un ticket defectuoso NUNCA detiene el proceso: se rechaza, se registra
    el motivo y se continúa con el siguiente.
    """
    resumen = Resumen()
    archivos = listar_tickets(carpeta)
    resumen.archivos = len(archivos)
    log.info("Se han encontrado %d ficheros .txt en %s", len(archivos), carpeta)

    for ruta in archivos:
        _procesar_ticket(ruta, resumen, estricto)

    if resumen.cargados:
        generar_sql(salida, resumen.catalogo, resumen.cargados, origen=str(carpeta))
        log.info("Fichero SQL generado: %s", salida)
    return resumen
