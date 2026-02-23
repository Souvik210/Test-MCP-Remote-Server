import sys
from pathlib import Path
from fastmcp import FastMCP
from statistics import mean, median


mcp = FastMCP(name='Math Server')

@mcp.tool()
async def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.tool()
async def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

@mcp.tool()
async def calculate_mean(numbers: list[float]) -> float:
    """Calculate mean of numbers."""
    return mean(numbers)

@mcp.tool()
async def calculate_median(numbers: list[float]) -> float:
    """Calculate median of numbers."""
    return median(numbers)

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
    )