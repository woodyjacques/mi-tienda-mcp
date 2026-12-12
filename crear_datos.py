"""Crea tienda.db con clientes y pedidos inventados. Ejecútalo una sola vez (si lo repites, empieza de cero)."""
import sqlite3
from pathlib import Path

DB = Path(__file__).parent / "tienda.db"

con = sqlite3.connect(DB)
con.executescript("""
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS clientes;
CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, ciudad TEXT);
CREATE TABLE pedidos (id INTEGER PRIMARY KEY, cliente_id INTEGER, producto TEXT, total REAL, estado TEXT);
""")
con.executemany("INSERT INTO clientes VALUES (?, ?, ?)", [
    (1, "Ana Torres", "Santiago"),
    (2, "Luis Peña", "Bogotá"),
    (3, "Marta Ruiz", "Lima"),
])
con.executemany("INSERT INTO pedidos VALUES (?, ?, ?, ?, ?)", [
    (101, 1, "Teclado mecánico", 80, "pendiente"),
    (102, 1, "Mouse", 25, "enviado"),
    (103, 2, "Monitor 27 pulgadas", 210, "pendiente"),
    (104, 3, "Audífonos", 60, "pendiente"),
])
con.commit()
con.close()
print("Listo: tienda.db creada con 3 clientes y 4 pedidos")
