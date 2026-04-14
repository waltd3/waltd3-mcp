from datetime import datetime
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("waltd3-mcp", json_response=True)


@mcp.tool()
def ping(message: str = "hello") -> dict:
    """Echo a simple message back to the caller."""
    return {
        "ok": True,
        "reply": message,
    }


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


@mcp.tool()
def get_time() -> dict:
    """Return the current local server time."""
    now = datetime.now().astimezone()
    return {
        "iso": now.isoformat(),
        "timezone": str(now.tzinfo),
    }
