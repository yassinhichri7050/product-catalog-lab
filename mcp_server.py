# mcp_server.py
import sys
from pathlib import Path
from typing import List, Dict, Any

# Make project folder importable
sys.path.append(str(Path(__file__).parent.resolve()))

# Assurez-vous que le package fastmcp est installé : pip install fastmcp
from fastmcp import FastMCP
# On importe les données depuis main.py
from main import products_db

mcp = FastMCP(name="Product Catalog MCP Server")

@mcp.tool()
def list_products() -> List[Dict[str, Any]]:
    """List all available products with their ID, name, price, and description."""
    # product.model_dump() works with pydantic v2; if v1, use .dict()
    return [product.model_dump() for product in products_db]

@mcp.tool()
def get_product(product_id: int) -> Dict[str, Any]:
    """Retrieve details of a specific product by its ID.
    Args:
        product_id: The unique identifier of the product.
    """
    for product in products_db:
        if product.id == product_id:
            return product.model_dump()
    # For MCP tools we can return error object or raise; returning error for simplicity:
    return {"error": "Product not found"}

if __name__ == "__main__":
    # Default FastMCP.run() binds to 8001 (FastMCP default) — si conflict, passe port param
    mcp.run()
