#!/usr/bin/env python3
"""Punto de entrada del script.

Uso:
    python build_insert_from_tickets.py facturas/

Genera InsertUnderlineTicket.sql con los INSERT para poblar la BD MySQL
(crear antes la BD con sql/ddl.sql) y errores_procesamiento.log con los
tickets o líneas que no se pudieron procesar y el motivo.

Ayuda completa:  python build_insert_from_tickets.py --help
"""

import sys

if sys.version_info < (3, 10):
    sys.exit("Este script necesita Python 3.10 o superior.")

from ticket_miner.cli import main  # noqa: E402  (tras comprobar la versión)

if __name__ == "__main__":
    sys.exit(main())
