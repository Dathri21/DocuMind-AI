from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from app.services.hallucination_checker import check_hallucination
from app.core.security import get_current_user


router = APIRouter(
    prefix="/hallucination",
    tags=["Hallucination Detection"]
)


class HallucinationRequest(BaseModel):
    answer: str
    context: str


@router.post("/check")
async def detect_hallucination(
    request: HallucinationRequest,
    current_user=Depends(get_current_user)
):
    try:
        result = check_hallucination(
            answer=request.answer,
            context=request.context
        )

        return {
            "message": "Hallucination check completed",
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        print("HALLUCINATION CHECK ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Hallucination detection failed"
        )