from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.normalize_service import normalize_text

router = APIRouter()

class NormalizeRequest(BaseModel):
    text: str

@router.post("/normalize")
async def normalize(req: NormalizeRequest):
    try:
        return await normalize_text(req.text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal error while normalizing text.")

@router.post("/process")
async def process(req: NormalizeRequest):
    return await normalize(req)
