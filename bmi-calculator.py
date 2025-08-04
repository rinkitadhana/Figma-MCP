from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool()
def bmi_calculator(weight_kg: float, height_m: float) -> float:
    """Calculate BMI given weight in kg and height in meters
    
    Args:
        weight_kg (float): Weight in kilograms
        height_m (float): Height in meters

    Returns:
        float: Body Mass Index (BMI) value
    """
    return weight_kg / (height_m ** 2)

