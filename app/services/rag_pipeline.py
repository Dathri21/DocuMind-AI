
import os
from dotenv import load_dotenv
from google import genai
from sqlalchemy.orm import Session

from app.services.retriever import retrieve_relevant_chunks
from app.services.reranker import rerank_chunks
from app.services.conversation_db import (
    add_message,
    get_conversation_history
)

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)


def generate_answer(
    question: str,
    document_id: str,
    db: Session,
    user_id: int,
    top_k: int = 3,
    session_id: str = "default"
) -> dict:

    # Get previous conversation history first
    history = get_conversation_history(
        db,
        user_id,
        session_id,
        max_messages=10
    )

    # Build contextual search query
    history_context = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in history[-6:]
    )

    retrieval_query = (
        f"{history_context}\n"
        f"Current question: {question}"
    )

    # Retrieve relevant document chunks
    retrieved_chunks = retrieve_relevant_chunks(
        question=retrieval_query,
        document_id=document_id,
        top_k=top_k * 3
    )

    # Rerank retrieved chunks
    retrieved_chunks = rerank_chunks(
        question=retrieval_query,
        retrieved_chunks=retrieved_chunks,
        top_k=top_k
    )

    # Handle no relevant information
    if not retrieved_chunks:
        answer = "No relevant information was found in the document."

        add_message(db, user_id, session_id, "user", question)
        add_message(db, user_id, session_id, "assistant", answer)

        return {
            "answer": answer,
            "sources": []
        }

    # Prepare conversation history
    history_text = ""

    for message in history:
        history_text += (
            f"{message['role'].upper()}: "
            f"{message['content']}\n"
        )

    # Prepare document context
    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):
        filename = chunk["metadata"]["filename"]
        chunk_index = chunk["metadata"]["chunk_index"]

        context_parts.append(
            f"[Source {index}: {filename}, Chunk {chunk_index}]\n"
            f"{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are DocuMind AI, an intelligent document assistant.

Use previous conversation history to understand follow-up questions.

Answer using only the provided document context.

CONVERSATION HISTORY:
{history_text if history_text else "No previous conversation."}

DOCUMENT CONTEXT:
{context}

CURRENT USER QUESTION:
{question}

Rules:
1. Do not invent information.
2. If the answer is not present in the document context, say so.
3. Use conversation history to understand references and follow-up questions.
4. Keep answers clear and concise.
5. Mention source references supporting your answer.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text

    if not answer:
        raise ValueError("Gemini returned an empty answer")

    # Save conversation messages
    add_message(db, user_id, session_id, "user", question)
    add_message(db, user_id, session_id, "assistant", answer)

    # Prepare sources
    sources = [
        {
            "filename": chunk["metadata"]["filename"],
            "chunk_index": chunk["metadata"]["chunk_index"],
            "text": chunk["text"],
            "distance": chunk["distance"],
            "rerank_score": chunk["rerank_score"]
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": answer,
        "sources": sources
    }
