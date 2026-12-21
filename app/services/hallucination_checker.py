
from google import genai
import os

from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")


client = genai.Client(api_key=api_key)


def check_hallucination(
    answer: str,
    context: str
) -> dict:

    if not answer.strip():
        raise ValueError("Answer cannot be empty")

    if not context.strip():
        raise ValueError("Context cannot be empty")

    prompt = f"""
You are a factual verification assistant.

Your task is to check whether the answer is supported by the provided context.

DOCUMENT CONTEXT:
{context}

GENERATED ANSWER:
{answer}

Instructions:
1. Identify claims in the answer that are not supported by the context.
2. Do not treat missing information as proof that a claim is false.
3. Distinguish supported claims from unsupported claims.
4. Do not invent facts.
5. Return valid JSON only.

Use this JSON structure:

{{
    "is_faithful": true,
    "supported_claims": [],
    "unsupported_claims": [],
    "explanation": ""
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty verification result")

    import json

    try:
        return json.loads(response.text)
    except json.JSONDecodeError:
        raise ValueError("Gemini returned invalid JSON")
