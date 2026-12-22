"""grok-briefing: structured research briefs powered by Grok."""

from .agent import briefing, summarize
from .client import GrokAPIError, GrokClient

__all__ = ["GrokAPIError", "GrokClient", "briefing", "summarize"]
__version__ = "0.1.0"
