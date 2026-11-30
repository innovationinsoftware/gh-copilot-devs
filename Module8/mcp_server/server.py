from fastmcp import FastMCP

mcp = FastMCP("helloMCP")

@mcp.tool()
def ping() -> str:
    """Returns 'pong'."""
    return "pong"

if __name__ == "__main__":
    mcp.run(transport="stdio")
