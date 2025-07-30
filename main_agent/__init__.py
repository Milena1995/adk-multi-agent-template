"""
Main Agent Module
path: project_starter/main_agent
================

Primary LLM orchestrator that controls workflow and delegates to sub-agents.
Contains the main agent and all its sub-agents in a hierarchical structure.
"""

from .agent import root_agent
from .sub_agents import sequential_agent

# Export for use by other modules above this level
__all__ = [
    "root_agent",
    "sequential_agent"
]