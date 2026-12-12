# mi-tienda · tu primer servidor MCP

Servidor MCP de ejemplo que conecta Claude Code con la base de datos SQLite de una tienda.
Es el código del video **«Crea tu primer servidor MCP desde cero»** de @IngWoody.

## Lo que necesitas

- Python 3.11 o más nuevo → https://www.python.org/downloads/
- Claude Code → https://claude.com/claude-code

## Pasos

```bash
# 1. crea el entorno e instala la librería MCP
python3.11 -m venv .venv
.venv/bin/pip install "mcp[cli]"

# 2. crea la base de datos con datos de ejemplo (tienda.db)
.venv/bin/python crear_datos.py

# 3. conecta el servidor a Claude Code
claude mcp add tienda -- "$PWD/.venv/bin/python" "$PWD/servidor.py"

# 4. pruébalo
claude
```

En Windows usa `.venv\Scripts\python` en lugar de `.venv/bin/python`.

## Pruébalo con estas preguntas

- ¿Qué pedidos tengo pendientes?
- Busca al cliente Ana
- Marca el pedido 101 como enviado

## Archivos

- `crear_datos.py` · crea `tienda.db` con clientes y pedidos de ejemplo
- `servidor.py` · el servidor MCP con tres herramientas: `pedidos_pendientes`, `buscar_cliente` y `marcar_enviado`
