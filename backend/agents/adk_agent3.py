"""Compatibility wrapper — re-export the new insights_agent package API.

This file is retained for backward compatibility with existing imports.
"""
from backend.agents.insights_agent.agent import root_agent, call_agent_run

__all__ = ["root_agent", "call_agent_run"]
