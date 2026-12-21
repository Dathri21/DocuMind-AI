
from collections import defaultdict


# Store conversation history separately for each session
conversation_store = defaultdict(list)


def add_message(
    session_id: str,
    role: str,
    content: str
) -> None:

    if role not in {"user", "assistant"}:
        raise ValueError("Role must be user or assistant")

    if not session_id.strip():
        raise ValueError("Session ID cannot be empty")

    if not content.strip():
        raise ValueError("Message content cannot be empty")

    conversation_store[session_id].append({
        "role": role,
        "content": content
    })


def get_conversation_history(
    session_id: str,
    max_messages: int = 10
) -> list[dict]:

    if max_messages <= 0:
        raise ValueError("max_messages must be greater than zero")

    return conversation_store[session_id][-max_messages:]


def clear_conversation(session_id: str) -> None:

    conversation_store.pop(session_id, None)
