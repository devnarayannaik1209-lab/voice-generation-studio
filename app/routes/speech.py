from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/speech", tags=["speech"])


class SynthesisRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    voice_id: str = Field(min_length=1)


@router.post("/synthesize")
def synthesize(request: SynthesisRequest):
    return {
        "voice_id": request.voice_id,
        "text": request.text,
        "audio": None,
        "message": "Configure a voice provider to generate audio",
    }
