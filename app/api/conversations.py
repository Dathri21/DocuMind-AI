
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Conversation, ChatMessage
from app.core.security import get_current_user
from app.services.conversation_db import get_conversation_history

router = APIRouter(
    prefix="/conversations",
    tags=["Conversation Management"]
)


class HistoryRequest(BaseModel):
    session_id: str
    max_messages: int = Field(default=50, ge=1, le=200)


@router.post("/history")
def conversation_history(
    request: HistoryRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.user_id == current_user.id,
        Conversation.session_id == request.session_id
    ).first()

    if not conversation:
        return {
            "session_id": request.session_id,
            "total_messages": 0,
            "messages": []
        }

    messages = get_conversation_history(
        db=db,
        user_id=current_user.id,
        session_id=request.session_id,
        max_messages=request.max_messages
    )

    return {
        "session_id": request.session_id,
        "total_messages": len(messages),
        "messages": messages
    }


@router.delete("/{session_id}")
def delete_conversation(
    session_id: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversation = db.query(Conversation).filter(
        Conversation.user_id == current_user.id,
        Conversation.session_id == session_id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    try:
        db.query(ChatMessage).filter(
            ChatMessage.conversation_id == conversation.id
        ).delete(synchronize_session=False)

        db.delete(conversation)
        db.commit()

        return {
            "message": "Conversation deleted successfully",
            "session_id": session_id
        }

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to delete conversation"
        )

@router.get("/")
def list_conversations(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversations = (
        db.query(Conversation)
        .filter(Conversation.user_id == current_user.id)
        .order_by(Conversation.created_at.desc())
        .all()
    )

    return {
        "total_conversations": len(conversations),
        "conversations": [
            {
                "session_id": conversation.session_id,
                "created_at": conversation.created_at
            }
            for conversation in conversations
        ]
    }
