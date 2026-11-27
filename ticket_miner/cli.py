"""Interfaz de línea de comandos.

Un script NO pide datos con input(): todo se le pasa en la línea de
ejecución, lo que permite automatizarlo (cron, CI, otro script...)::

    python build_insert_from_tickets.py facturas/
    python build_insert_from_tickets.py facturas/ -o salida.sql --log errores.log -v

Códigos de salida (estándar en CLI):
    0 -> SQL generado (puede haber tickets rechazados: ver log)
    1 -> error fatal (carpeta inexistente, sin .txt, ningún ticket válido)
    2 -> argumentos incorrectos (lo gestiona argparse)
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from . import __version__
from .procesador import Resumen, procesar_carpeta

SALIDA_POR_DEFECTO = "InsertUnderlineTicket.sql"
LOG_POR_DEFECTO = "errores_procesamiento.log"


def crear_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="build_insert_from_tickets.py",
        description="Lee tickets de supermercado (.txt) de una carpeta y genera un "
                    "fichero SQL con los INSERT para poblar la base de datos MySQL.",
        epilog="Ejemplo: python build_insert_from_tickets.py facturas/",
    )
    p.add_argument("carpeta", type=Path, help="carpeta que contiene los tickets .txt")
    p.add_argument("-o", "--salida", type=Path, default=Path(SALIDA_POR_DEFECTO),
                   help=f"fichero SQL de salida (por defecto: {SALIDA_POR_DEFECTO})")
    p.add_argument("--log", type=Path, default=Path(LOG_POR_DEFECTO),
                   help=f"fichero de log de errores (por defecto: {LOG_POR_DEFECTO})")
    p.add_argument("--estricto", action="store_true",
                   help="rechaza el ticket entero si cualquier línea o total es incorrecto "
                        "(por defecto solo se descarta la línea errónea)")
    nivel = p.add_mutually_exclusive_group()
    nivel.add_argument("-v", "--verbose", action="store_true",
                       help="muestra el detalle de cada ticket procesado")
    nivel.add_argument("-q", "--silencioso", action="store_true",
                       help="solo muestra errores")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def configurar_logging(ruta_log: Path, verbose: bool, silencioso: bool) -> None:
    """Consola (nivel según flags) + fichero de log (siempre completo)."""
    raiz = logging.getLogger("ticket_miner")
    raiz.setLevel(logging.DEBUG)
    raiz.handlers.clear()

    consola = logging.StreamHandler(sys.stderr)
    consola.setLevel(logging.ERROR if silencioso else logging.DEBUG if verbose else logging.INFO)
    consola.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
    raiz.addHandler(consola)

    ruta_log.parent.mkdir(parents=True, exist_ok=True)
    fichero = logging.FileHandler(ruta_log, mode="w", encoding="utf-8")
    fichero.setLevel(logging.DEBUG)
    fichero.setFormatter(logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s",
                                           datefmt="%Y-%m-%d %H:%M:%S"))
    raiz.addHandler(fichero)


def imprimir_resumen(r: Resumen, salida: Path, ruta_log: Path) -> None:
    c = r.catalogo
    lineas = sum(len(t.lineas) for t in r.cargados)
    print()
    print("=" * 56)
    print(" RESUMEN DEL PROCESAMIENTO")
    print("=" * 56)
    print(f" Ficheros .txt leídos ........ {r.archivos}")
    print(f" Tickets cargados ............ {len(r.cargados)}")
    print(f" Tickets rechazados .......... {len(r.rechazados)}")
    print(f" Líneas de ticket ............ {lineas}")
    print(f" Líneas descartadas .......... {r.lineas_descartadas}")
    print(f" Avisos / errores en log ..... {len(r.incidencias) + len(r.rechazados)}")
    print("-" * 56)
    print(f" Sucursales: {len(c.sucursales)}  "
          f"Empleados: {len(c.empleados)}")
    print(f" Productos: {len(c.productos)}  Métodos de pago: {len(c.metodos_pago)}")
    print("-" * 56)
    if r.cargados:
        print(f" SQL generado -> {salida.resolve()}")
    print(f" Log          -> {ruta_log.resolve()}")
    if r.rechazados:
        print("\n Tickets NO cargados:")
        for archivo, motivo in r.rechazados.items():
            print(f"   - {archivo}: {motivo}")
    print("=" * 56)


def forzar_utf8_en_consola() -> None:
    """Multiplataforma: en Windows, si la salida va a una tubería o a un
    terminal no UTF-8, las tildes saldrían rotas. Se fuerza UTF-8."""
    for flujo in (sys.stdout, sys.stderr):
        codificacion = (getattr(flujo, "encoding", "") or "").lower()
        if codificacion != "utf-8" and hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", errors="replace")


def main(argv: list[str] | None = None) -> int:
    forzar_utf8_en_consola()
    args = crear_parser().parse_args(argv)
    configurar_logging(args.log, args.verbose, args.silencioso)
    try:
        return ejecutar(args)
    finally:
        # Cerrar el fichero de log (en Windows un fichero abierto queda bloqueado).
        raiz = logging.getLogger("ticket_miner")
        for manejador in list(raiz.handlers):
            manejador.close()
            raiz.removeHandler(manejador)


def ejecutar(args: argparse.Namespace) -> int:
    """Lógica principal una vez configurado el logging."""
    log = logging.getLogger("ticket_miner")

    if not args.carpeta.is_dir():
        log.critical("La carpeta '%s' no existe o no es un directorio", args.carpeta)
        return 1

    resumen = procesar_carpeta(args.carpeta, args.salida, estricto=args.estricto)

    if resumen.archivos == 0:
        log.critical("No hay ficheros .txt en '%s'", args.carpeta)
        return 1
    if not resumen.cargados:
        log.critical("Ningún ticket es válido: no se ha generado el fichero SQL")
        if not args.silencioso:
            imprimir_resumen(resumen, args.salida, args.log)
        return 1

    if not args.silencioso:
        imprimir_resumen(resumen, args.salida, args.log)
    return 0
