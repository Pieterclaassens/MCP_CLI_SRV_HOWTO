import asyncio
from fastmcp import Client
from mcpserver import mcp  # Imports the mcp object from server.py

async def main():
    # Connect directly to the server object in memory
    async with Client(mcp) as client:
        # 1. List available tools
        tools = await client.list_tools()
        print("Available tools:", [t.name for t in tools])

        # 2. Call your tool
        result = await client.call_tool("add_numbers", {"a": 92, "b": 8})
        print("Tool result:", result)

if __name__ == "__main__":
    asyncio.run(main())
