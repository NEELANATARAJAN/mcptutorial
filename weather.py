from mcp.server.fastmcp import FastMCP

mcp=FastMCP("weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """ Get current weather for the given location."""

    return f"The current weather in {location} is sunny with a temperature of 26 degrees Celsius."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
