-- =====================================================================
--  ddl.sql  ·  DDL de la base de datos `supermercado_tickets`
--  Ejecutar UNA vez en MySQL Workbench / phpMyAdmin ANTES de
--  InsertUnderlineTicket.sql.
--
--  Modelo normalizado (3FN) obtenido del análisis de los tickets:
--    sucursal 1─N ticket N─1 empleado
--    ticket 1─N ticket_linea N─1 producto
--    ticket 1─1 pago N─1 metodo_pago
-- =====================================================================

DROP DATABASE IF EXISTS supermercado_tickets;
CREATE DATABASE supermercado_tickets
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_spanish_ci;
USE supermercado_tickets;

-- ---------------------------------------------------------------------
-- SUCURSAL: tienda física. Se identifica por su dirección y ciudad.
-- ---------------------------------------------------------------------
CREATE TABLE sucursal (
    id_sucursal   INT UNSIGNED  AUTO_INCREMENT PRIMARY KEY,
    direccion     VARCHAR(150)  NOT NULL,
    ciudad        VARCHAR(80)   NOT NULL,
    telefono      CHAR(9)       NOT NULL,
    CONSTRAINT uq_sucursal_direccion UNIQUE (direccion, ciudad)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- EMPLEADO: cajero. Su código (p.ej. '015') viene en el ticket y es
-- su clave natural: se guarda como CHAR para conservar los ceros.
-- ---------------------------------------------------------------------
CREATE TABLE empleado (
    id_empleado   INT UNSIGNED  AUTO_INCREMENT PRIMARY KEY,
    codigo        CHAR(3)       NOT NULL,
    nombre        VARCHAR(50)   NOT NULL,
    apellidos     VARCHAR(80)   NOT NULL,
    CONSTRAINT uq_empleado_codigo UNIQUE (codigo)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- PRODUCTO: catálogo. El ticket no trae código de artículo, así que la
-- clave natural es la descripción. unidad_medida distingue artículos
-- por unidad (UD) de los vendidos a peso (KG).
-- ---------------------------------------------------------------------
CREATE TABLE producto (
    id_producto     INT UNSIGNED   AUTO_INCREMENT PRIMARY KEY,
    nombre          VARCHAR(100)   NOT NULL,
    unidad_medida   ENUM('UD','KG') NOT NULL,
    precio_unitario DECIMAL(10,2)  NOT NULL,
    CONSTRAINT uq_producto_nombre UNIQUE (nombre),
    CONSTRAINT ck_producto_precio CHECK (precio_unitario >= 0)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- METODO_PAGO: tabla de dominio (TARJETA, EFECTIVO...).
-- ---------------------------------------------------------------------
CREATE TABLE metodo_pago (
    id_metodo_pago  TINYINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nombre          VARCHAR(30)      NOT NULL,
    CONSTRAINT uq_metodo_pago_nombre UNIQUE (nombre)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- TICKET: cabecera de la venta. `numero` es el nº impreso (único).
-- Se guardan los totales impresos para poder auditar el ticket.
-- ---------------------------------------------------------------------
CREATE TABLE ticket (
    id_ticket       INT UNSIGNED   AUTO_INCREMENT PRIMARY KEY,
    numero          VARCHAR(20)    NOT NULL,
    fecha_hora      DATETIME       NOT NULL,
    id_sucursal     INT UNSIGNED   NOT NULL,
    id_empleado     INT UNSIGNED   NOT NULL,
    subtotal        DECIMAL(10,2)  NOT NULL,
    iva_porcentaje  DECIMAL(5,2)   NOT NULL,
    iva_importe     DECIMAL(10,2)  NOT NULL,
    total           DECIMAL(10,2)  NOT NULL,
    CONSTRAINT uq_ticket_numero UNIQUE (numero),
    CONSTRAINT fk_ticket_sucursal FOREIGN KEY (id_sucursal)
        REFERENCES sucursal (id_sucursal)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_ticket_empleado FOREIGN KEY (id_empleado)
        REFERENCES empleado (id_empleado)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    INDEX ix_ticket_fecha (fecha_hora)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- TICKET_LINEA: detalle. PK compuesta (ticket, nº de línea) porque un
-- mismo producto podría aparecer dos veces en el mismo ticket.
-- cantidad DECIMAL(10,3) admite unidades (2) y peso (2.500 kg).
-- ---------------------------------------------------------------------
CREATE TABLE ticket_linea (
    id_ticket        INT UNSIGNED      NOT NULL,
    num_linea        SMALLINT UNSIGNED NOT NULL,
    id_producto      INT UNSIGNED      NOT NULL,
    cantidad         DECIMAL(10,3)     NOT NULL,
    precio_unitario  DECIMAL(10,2)     NOT NULL,
    importe          DECIMAL(10,2)     NOT NULL,
    PRIMARY KEY (id_ticket, num_linea),
    CONSTRAINT fk_linea_ticket FOREIGN KEY (id_ticket)
        REFERENCES ticket (id_ticket)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_linea_producto FOREIGN KEY (id_producto)
        REFERENCES producto (id_producto)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT ck_linea_cantidad CHECK (cantidad > 0)
) ENGINE = InnoDB;

-- ---------------------------------------------------------------------
-- PAGO: cómo se pagó cada ticket. 1:1 con ticket (UNIQUE id_ticket).
-- autorizacion solo existe en pagos con tarjeta (NULL en efectivo).
-- ---------------------------------------------------------------------
CREATE TABLE pago (
    id_pago         INT UNSIGNED     AUTO_INCREMENT PRIMARY KEY,
    id_ticket       INT UNSIGNED     NOT NULL,
    id_metodo_pago  TINYINT UNSIGNED NOT NULL,
    importe         DECIMAL(10,2)    NOT NULL,
    autorizacion    VARCHAR(20)      NULL,
    CONSTRAINT uq_pago_ticket UNIQUE (id_ticket),
    CONSTRAINT fk_pago_ticket FOREIGN KEY (id_ticket)
        REFERENCES ticket (id_ticket)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_pago_metodo FOREIGN KEY (id_metodo_pago)
        REFERENCES metodo_pago (id_metodo_pago)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE = InnoDB;
