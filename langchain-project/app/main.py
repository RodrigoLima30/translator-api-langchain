from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.config import settings
from app.schemas import (
    BatchRequest,
    BatchResponse,
    HealthResponse,
    TranslationResponse,
    TranslateRequest,
)
from app.services import TranslationService


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.title,
        version=settings.version,
        description=settings.description,
    )

    app.state.translation_service = TranslationService()

    @app.get("/health", response_model=HealthResponse)
    def health() -> dict:
        return {
            "ok": True,
            "service_initialized": True,
            "app": settings.title,
            "version": settings.version,
        }

    @app.get("/", response_class=HTMLResponse)
    def home() -> HTMLResponse:
        return HTMLResponse(content="""
        <html>
          <body style="font-family: Arial; padding: 24px;">
            <h1>Translator API</h1>
            <p>API profissional pronta para uso.</p>
            <ul>
              <li><a href="/playground">Playground</a></li>
              <li><a href="/docs">Documentação Swagger</a></li>
            </ul>
          </body>
        </html>
        """)

    @app.get("/playground", response_class=HTMLResponse)
    def playground() -> HTMLResponse:
        html_path = Path(__file__).parent / "templates" / "playground.html"
        return HTMLResponse(content=html_path.read_text(encoding="utf-8"))

    @app.post("/translate", response_model=TranslationResponse)
    def translate(req: TranslateRequest) -> dict:
        try:
            result = app.state.translation_service.translate(
                text=req.text,
                language=req.language,
                tone=req.tone,
            )
            return {"result": result}
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.post("/batch", response_model=BatchResponse)
    def batch_translate(req: BatchRequest) -> dict:
        try:
            items = [item.model_dump() for item in req.items]
            results = app.state.translation_service.batch_translate(items)
            return {"results": results}
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=500, detail=str(exc)) from exc

    @app.get("/stream")
    def stream(text: str, language: str, tone: str):
        try:
            generator = app.state.translation_service.stream_translation(
                text=text,
                language=language,
                tone=tone,
            )
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=500, detail=str(exc)) from exc
        return StreamingResponse(
            (chunk.encode("utf-8") for chunk in generator),
            media_type="text/plain",
        )

    @app.get("/examples")
    def examples() -> dict:
        return {
            "sample_request": {
                "text": "Olá mundo",
                "language": "Inglês",
                "tone": "formal",
            },
            "alternative_requests": [
                {
                    "text": "Necesito ayuda",
                    "language": "Inglês",
                    "tone": "casual",
                },
                {
                    "text": "Merci beaucoup",
                    "language": "Português",
                    "tone": "neutro",
                },
            ],
        }

    return app


app = create_app()
