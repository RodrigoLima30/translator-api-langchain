from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# Carrega as variáveis de ambiente do arquivo .env.
load_dotenv()


class ChatbotService:
    """Serviço de tradução usando LangChain + OpenAI.

    Este serviço demonstra como montar uma chain moderna com LCEL,
    usando ChatPromptTemplate, ChatOpenAI e StrOutputParser.
    """

    def __init__(self) -> None:
        # Valida se a chave da API existe antes de criar o modelo.
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "OPENAI_API_KEY não encontrada. "
                "Crie um arquivo .env a partir de .env.example."
            )

        # Modelo oficial da OpenAI via ChatOpenAI.
        model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        self.model = ChatOpenAI(
            model=model_name,
            api_key=self.api_key,
            temperature=0,
        )

        # Prompt template com placeholders: {language}, {text}, {tone}.
        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "Você é um tradutor profissional. Traduza o texto para {language} "
                    "usando um tom {tone}.",
                ),
                ("human", "{text}"),
            ]
        )

        # Cria a chain usando o operador | (LCEL).
        # Fluxo: PromptTemplate -> ChatOpenAI -> StrOutputParser.
        self.chain = self.prompt | self.model | StrOutputParser()

    def translate(self, text: str, language: str, tone: str) -> str:
        """Executa a tradução usando .invoke()."""
        return self.chain.invoke(
            {
                "text": text,
                "language": language,
                "tone": tone,
            }
        )

    def stream_translation(self, text: str, language: str, tone: str):
        """Executa a tradução usando .stream()."""
        return self.chain.stream(
            {
                "text": text,
                "language": language,
                "tone": tone,
            }
        )

    def batch_translate(self, items: list[dict[str, str]]) -> list[str]:
        """Executa várias traduções usando .batch()."""
        return self.chain.batch(items)

    def translate_with_messages(self, text: str, language: str, tone: str) -> str:
        """Exemplo de uso direto com HumanMessage e SystemMessage."""
        messages = [
            SystemMessage(
                content=f"Traduza o texto para {language} usando um tom {tone}."
            ),
            HumanMessage(content=text),
        ]

        response = self.model.invoke(messages)
        return response.content
