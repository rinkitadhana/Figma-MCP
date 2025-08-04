from mcp.server.fastmcp import FastMCP
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
FIGMA_API_TOKEN = os.getenv("FIGMA_API_TOKEN")

mcp = FastMCP("Figma MCP")

@mcp.tool()
def fetch_figma_nodes(file_key: str, node_ids: list[str]):
    headers = {"X-Figma-Token": FIGMA_API_TOKEN}
    url = f"https://api.figma.com/v1/files/{file_key}/nodes?ids={node_ids}"
    response = requests.get(url, headers=headers)
    
    if(response.status_code != 200):
        return f"Error fetching Figma nodes: {response.status_code} {response.text}"
    
    return response.json()
        
@mcp.tool()
def get_node(file_key: str, node_id: str) -> dict:
        """Get a specific node from a Figma file

        Args:
            file_key (str): The file key found in the shared Figma URL, e.g. if url is https://www.figma.com/proto/do4pJqHwNwH1nBrrscu6Ld/Untitled?page-id=0%3A1&node-id=0-3&viewport=361%2C361%2C0.08&t=9SVttILbgMlPWuL0-1&scaling=min-zoom&content-scaling=fixed&starting-point-node-id=0%3A3, then the file key is do4pJqHwNwH1nBrrscu6Ld
            node_id (str): The ID of the node to retrieve, has to be in format x:x, e.g. in url it will be like 0-3, but it should be 0:3

        Returns:
            dict: The node data if found, empty dict if not found
        """
        # Convert node_id format if needed (from 0-3 to 0:3)
        if "-" in node_id and ":" not in node_id:
            node_id = node_id.replace("-", ":")
        
        response = fetch_figma_nodes(file_key, node_id)
        if "error" in response:
            return {"error": response["error"]}
        
        return response
    