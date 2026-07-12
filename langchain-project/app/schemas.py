from typing import List

from pydantic import BaseModel, Field


class TranslateRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Texto a ser traduzido")
    language: str = Field(..., min_length=1, description="Idioma de destino")
    tone: str = Field(..., min_length=1, description="Tom da tradução")


class BatchRequest(BaseModel):
    items: List[TranslateRequest] = Field(..., min_length=1)


class TranslationResponse(BaseModel):
    result: str


class BatchResponse(BaseModel):
    results: List[str]


class HealthResponse(BaseModel):
    ok: bool
    service_initialized: bool
    app: str
    version: str


class ExampleResponse(BaseModel):
    sample_request: TranslateRequest
    alternative_requests: List[TranslateRequest]
