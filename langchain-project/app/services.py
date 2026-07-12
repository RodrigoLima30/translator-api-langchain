from __future__ import annotations

from services.chatbot import ChatbotService


class TranslationService:
    """Camada de serviço para encapsular o uso do ChatbotService."""

    def __init__(self, chatbot_service: ChatbotService | None = None) -> None:
        self._service = chatbot_service or ChatbotService()

    def translate(self, text: str, language: str, tone: str) -> str:
        return self._service.translate(text=text, language=language, tone=tone)

    def stream_translation(self, text: str, language: str, tone: str):
        return self._service.stream_translation(text=text, language=language, tone=tone)

    def batch_translate(self, items: list[dict[str, str]]) -> list[str]:
        return self._service.batch_translate(items)
