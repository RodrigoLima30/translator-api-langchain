from __future__ import annotations

"""Helper module to expose the ChatbotService and its chain for external servers.

This file intentionally avoids importing external serve frameworks. Instead it
provides `get_service()` and `get_chain()` helpers so you can import the chain
from tools like LangServe, FastAPI apps or testing harnesses without changing
the original `services/chatbot.py` implementation.

Usage (example):

    from services.export_chain import get_chain
    chain = get_chain()

Then register `chain` with your serve framework following its documentation.
"""

from typing import Any

from .chatbot import ChatbotService


_service: ChatbotService | None = None


def get_service() -> ChatbotService:
    global _service
    if _service is None:
        _service = ChatbotService()
    return _service


def get_chain() -> Any:
    """Return the underlying chain object (prompt | model | parser).

    The exact type depends on the LangChain version installed; treat it as
    an opaque runnable that can be invoked with `.invoke()`, `.stream()`,
    and `.batch()`.
    """
    return get_service().chain


def get_model() -> Any:
    """Return the ChatModel instance used by the service (e.g., ChatOpenAI)."""
    return get_service().model
