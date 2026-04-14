# waltd3-mcp

A minimal local MCP server in Python using `uv` and the official `mcp` Python SDK.

## Requirements

- macOS
- `uv` installed
- Python 3.12+

## Setup

```bash
uv sync
```

## Run locally

```bash
uv run python main.py
```

This starts the MCP server over **stdio**, which is what local MCP clients such as Claude Desktop and other local MCP-compatible tools typically use.

## Test with MCP Inspector

In one terminal, run the server through the inspector:

```bash
npx -y @modelcontextprotocol/inspector uv run python main.py
```

Then open the inspector UI it prints in your terminal.

## Included tools

- `ping(message)` → echoes a message
- `add(a, b)` → adds two integers
- `get_time()` → returns the current local timestamp

## Project layout

```text
waltd3-mcp/
├── .python-version
├── .gitignore
├── README.md
├── main.py
├── pyproject.toml
└── src/
    └── waltd3_mcp/
        ├── __init__.py
        └── server.py
```

## Example Claude Desktop config snippet

Adjust the path to where you unzip the project:

```json
{
  "mcpServers": {
    "waltd3-mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "/ABSOLUTE/PATH/TO/waltd3-mcp",
        "run",
        "python",
        "main.py"
      ]
    }
  }
}
```

## Update dependencies

```bash
uv lock --upgrade
uv sync
```
