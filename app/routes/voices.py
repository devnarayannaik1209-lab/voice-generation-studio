from fastapi import APIRouter, File, Form, HTTPException, UploadFile

router = APIRouter(prefix="/voices", tags=["voices"])


@router.post("/clone")
async def clone_voice(
    audio: UploadFile = File(...),
    consent_confirmation: str = Form(...),
):
    if not consent_confirmation.strip():
        raise HTTPException(status_code=400, detail="Consent confirmation is required")

    await audio.read()
    return {
        "voice_id": "configured-provider-required",
        "status": "consent_received",
    }
