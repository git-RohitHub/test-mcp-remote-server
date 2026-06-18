from fastmcp import FastMCP
import random 
import json

mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add_numbers(x:float,y:float):
    """Add two numbers together """
    return x + y 

@mcp.tool
def roll_dice(n_dice: int=1):
    """Roll n_dice 6-sided dice and return the result"""
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.resource("info://server")
def server_info():
    """Get Information About this Server"""
    info = {
        "name" : "Simple Calculator Server",
        "version": "1.0.0",
        "description":"A basic MCP server with math tools",
        "tools" : ["add_numbers","roll_dice"],
        "author":"Rohit Kumar"
    }
    return json.dumps(info,indent=2)
if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)

