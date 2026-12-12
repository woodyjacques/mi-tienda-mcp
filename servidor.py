import sqlite3
from pathlib import Path

from mcp.server import MCPServer

DB = Path(__file__).parent / "tienda.db"
mcp = MCPServer("tienda")


def consultar(sql, datos=()):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    filas = [dict(f) for f in con.execute(sql, datos)]
    con.close()
    return filas


@mcp.tool()
def pedidos_pendientes() -> list[dict]:
    """Devuelve los pedidos sin enviar, con el nombre del cliente."""
    return consultar("""
        SELECT p.id, c.nombre, p.producto, p.total
        FROM pedidos p JOIN clientes c ON c.id = p.cliente_id
        WHERE p.estado = 'pendiente'
    """)


@mcp.tool()
def buscar_cliente(nombre: str) -> list[dict]:
    """Busca clientes por nombre. Devuelve su ciudad y sus pedidos."""
    return consultar("""
        SELECT c.nombre, c.ciudad, p.id AS pedido, p.producto, p.estado
        FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id
        WHERE c.nombre LIKE ?
    """, (f"%{nombre}%",))


@mcp.tool()
def marcar_enviado(pedido_id: int) -> str:
    """Marca un pedido como enviado.
    Cambia datos reales: úsala solo si el usuario lo pide."""
    con = sqlite3.connect(DB)
    cambio = con.execute("""
        UPDATE pedidos SET estado = 'enviado'
        WHERE id = ? AND estado = 'pendiente'
    """, (pedido_id,)).rowcount
    con.commit()
    con.close()
    if cambio:
        return f"Pedido {pedido_id} enviado"
    return f"No hay un pedido pendiente con el número {pedido_id}"


if __name__ == "__main__":
    mcp.run(transport="stdio")
