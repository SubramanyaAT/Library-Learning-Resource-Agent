"""
agent.py (root) — Backward-compatibility redirect.

The real agent implementation is in agent/agent.py.
This file re-exports everything so that:
  from agent import build_agent, LibraryAgent
continues to work in app.py and main.py.
"""
from agent.agent import LibraryAgent, build_agent, SYSTEM_PROMPT
from agent.tools import ALL_TOOLS

__all__ = ["LibraryAgent", "build_agent", "SYSTEM_PROMPT", "ALL_TOOLS"]
