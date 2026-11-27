"""ticket_miner: minería de tickets de supermercado (.txt) -> inserts MySQL.

Paquete organizado por responsabilidades:

* ``modelos``     -> dataclasses del dominio y excepciones.
* ``validadores`` -> funciones puras y reutilizables que convierten texto en
                     datos (o lanzan ``ErrorFormato``).
* ``parser``      -> lee un ticket .txt y construye un ``Ticket``.
* ``catalogo``    -> registro en memoria que evita duplicados entre tickets.
* ``generador_sql`` -> escribe el fichero de inserts.
* ``cli``         -> interfaz de línea de comandos (argparse + logging).
"""

__version__ = "1.0.0"
