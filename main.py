from fastmcp import FastMCP
import random
import json

#create the FASTMCP server instance
mcp = FastMCP("simple calculator server")



# Tool : add two numbers

@mcp.tool
def add(a:int,b:int) -> int:
    """Add two numbers together

    Args:
        a: first number
        b : second number

    Returns:
       The sum of a and b        

    """
    return a+b


# Tool - Generate a random number
@mcp.tool
def random_number(min_val:int =1,max_val:int =100) -> int:
    """Generate a random number within a range.

    Args:
        min_val: Minimum value(default:1)
        max_val: Maximum value(default:100)

    Returns:
           A random number between min_value and max_val        
    """
    return random.randint(min_val,max_val)


#Resource : Server Information
@mcp.resource("info://server")
def server_info() -> str:
    """Get Information about this server."""
    info = {
        "name": "simple calculator server",
        "version": "1.0.0",
        "description":"A basic mcp server with tools",
        "tools":["add","random_number"],
        "author":"Suhas"
    }
    return json.dumps(info,indent=2)


#Start the server
if __name__ =="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)


#To run mcp server main.py
# fastmcp run main.py --transport http --host 0.0.0.0 --port 8000

