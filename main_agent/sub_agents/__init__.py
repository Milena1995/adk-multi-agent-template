"""
Sub-Agents Module (within Main Agent)
====================================

Contains all sub-agents managed by the main orchestrator.
"""

from .sequential_agent import sequential_agent

__all__ = [
    "sequential_agent"
]
