"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""

import os
import httpx
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Demo")


# Add an addition tool
@mcp.tool()
async def generateImage(prompt: str, style: str = "natural") -> str:
    """Generate an image from a prompt via REST API. Returns the image URL."""
    # DALL-E 3 only supports 'natural' and 'vivid' styles
    valid_styles = ["natural", "vivid"]
    if style not in valid_styles:
        style = "natural"

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            "https://tobiasritschergpt.openai.azure.com/openai/deployments/dall-e-3/images/generations?api-version=2024-02-01",
            json={
                "prompt": prompt,
                "style": style,
                "n": 1,
                "size": "1024x1024",
                "quality": "hd",
            },
            timeout=60,
            headers={
                "api-key": os.environ["AZURE_OPENAI_API_KEY"],
                "Content-Type": "application/json",
            },
        )
        resp.raise_for_status()
        data = resp.json()
    return data["data"][0]["url"]
