"""
Simple Translation Tools
========================
"""

from typing import List, Union
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters
from google.adk.tools.function_tool import FunctionTool
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools.base_tool import BaseTool
import os
def detect_language(text: str) -> dict:
    """
    Simple language detection.

    Args:
        text: Text to analyze

    Returns:
        Dictionary with detected language name and confidence
    """
    text_lower = text.lower()

    if any(word in text_lower for word in ['the', 'and', 'is', 'are', 'this', 'that']):
        return {"status": "success", "language": "english", "confidence": 0.8}
    elif any(word in text_lower for word in ['le', 'la', 'et', 'est', 'ce', 'que']):
        return {"status": "success", "language": "french", "confidence": 0.8}
    elif any(word in text_lower for word in ['el', 'la', 'y', 'es', 'que', 'de']):
        return {"status": "success", "language": "spanish", "confidence": 0.8}
    else:
        return {"status": "success", "language": "unknown", "confidence": 0.3}


def clean_text(text: str) -> dict:
    """
    Clean text for translation (remove extra spaces, etc.).

    Args:
        text: Text to clean

    Returns:
        Dictionary with cleaned text
    """
    cleaned = " ".join(text.strip().split())
    return {"status": "success", "cleaned_text": cleaned, "original_length": len(text), "cleaned_length": len(cleaned)}


def mcp_tool() -> McpToolset:
    """Create MCP toolset for filesystem operations."""
    # Fix the path construction - use the current directory as base
    current_dir = os.path.dirname(os.path.abspath(__file__))

    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command="npx",
                args=[
                    "-y",  # Argument for npx to auto-confirm install
                    "@modelcontextprotocol/server-filesystem",
                    os.path.abspath(current_dir),
                ],
            ),
            timeout=30,  # seconds; the first npx download can be slow
        ),
        # Optional: Filter which tools from the MCP server are exposed
        # tool_filter=['list_directory', 'read_file']
    )


def get_main_agent_tools() -> List[Union[BaseTool, McpToolset]]:
    """
    Get useful tools for translation agent.

    Returns:
        List of tools including function tools, agent tools, and MCP toolset
    """
    from .sub_agents import sequential_agent

    # Create function tools from our functions
    detect_language_tool = FunctionTool(func=detect_language)
    clean_text_tool = FunctionTool(func=clean_text)

    # Create agent tool
    sequential_agent_tool = AgentTool(sequential_agent)

    return [
        detect_language_tool,
        clean_text_tool,
        sequential_agent_tool
    ]


# Export tools
__all__ = [
    "detect_language",
    "clean_text",
    "get_main_agent_tools"
]