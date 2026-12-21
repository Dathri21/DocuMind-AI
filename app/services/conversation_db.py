
from sqlalchemy.orm import Session

from app.database.models import Conversation, ChatMessage


def get_or_create_conversation(
    db: Session,
    user_id: int,
    session_id: str
) -> Conversation:

    if not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    conversation = db.query(Conversation).filter(
        Conversation.user_id == user_id,
        Conversation.session_id == session_id
    ).first()

    if not conversation:
        conversation = Conversation(
            user_id=user_id,
            session_id=session_id
        )
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    return conversation


def add_message(
    db: Session,
    user_id: int,
    session_id: str,
    role: str,
    content: str
) -> None:

    if role not in {"user", "assistant"}:
        raise ValueError("Role must be user or assistant")

    if not content.strip():
        raise ValueError("Message content cannot be empty")

    conversation = get_or_create_conversation(
        db=db,
        user_id=user_id,
        session_id=session_id
    )

    message = ChatMessage(
        conversation_id=conversation.id,
        role=role,
        content=content
    )

    db.add(message)
    db.commit()


def get_conversation_history(
    db: Session,
    user_id: int,
    session_id: str,
    max_messages: int = 10
) -> list[dict]:

    if max_messages <= 0:
        raise ValueError("max_messages must be greater than zero")

    conversation = db.query(Conversation).filter(
        Conversation.user_id == user_id,
        Conversation.session_id == session_id
    ).first()

    if not conversation:
        return []

    messages = db.query(ChatMessage).filter(
        ChatMessage.conversation_id == conversation.id
    ).order_by(
        ChatMessage.id.desc()
    ).limit(max_messages).all()

    messages.reverse()

    return [
        {
            "role": message.role,
            "content": message.content
        }
        for message in messages
    ]
