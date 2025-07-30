"""
Project Starter - Hierarchical Agent Structure Template
=====================================================

This package demonstrates a clean hierarchical agent architecture with:
- Main LLM Agent as primary orchestrator
- Sequential Sub-Agent for ordered task execution
- Clear prompt separation and modular design

Usage:
    from project_starter.main_agent.agent import create_main_agent

    orchestrator = create_main_agent()
    response = orchestrator.execute({
        "input_data": {...},
        "process_type": "full_analysis"
    })
"""

__version__ = "1.0.0"
__author__ = "Worker-QA Team"

# Export main components for easy access
from .main_agent import root_agent, sequential_agent

__all__ = [
    "root_agent",
    "sequential_agent"
]
