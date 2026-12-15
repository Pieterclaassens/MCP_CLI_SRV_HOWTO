from fastmcp import FastMCP

# Initialize the server
mcp = FastMCP("demo-server")

@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two integers together and return the result."""
    return a + b

@mcp.tool
def get_system_status(service: str) -> str:
    """Check the mock status of an internal service."""
    statuses = {"auth": "operational", "billing": "degraded", "api": "operational"}
    return statuses.get(service.lower(), "unknown service")

if __name__ == "__main__":
    # Run locally via standard input/output (stdio)
    mcp.run(transport="stdio")
