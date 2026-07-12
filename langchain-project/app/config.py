from dataclasses import dataclass


@dataclass(frozen=True)
class AppSettings:
    title: str = "LangChain Translator API"
    version: str = "1.1.0"
    description: str = (
        "API profissional de tradução com FastAPI, LangChain e OpenAI."
    )


settings = AppSettings()
