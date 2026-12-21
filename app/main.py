from fastapi import FastAPI

from app.routes.speech import router as speech_router
from app.routes.voices import router as voices_router

app = FastAPI(
    title="Voice Generation Studio",
    description="Text-to-speech and consent-aware voice cloning API",
    version="0.1.0",
)

app.include_router(voices_router)
app.include_router(speech_router)


@app.get("/health")
def health():
    return {"status": "ok"}
