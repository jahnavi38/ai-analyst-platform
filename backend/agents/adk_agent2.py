"""Compatibility wrapper — re-export the new analysis_agent package API.

This file kept for backward compatibility with imports that referenced
`backend.agents.adk_agent2`.
"""
from backend.agents.analysis_agent.agent import root_agent, call_agent_run

__all__ = ["root_agent", "call_agent_run"]
