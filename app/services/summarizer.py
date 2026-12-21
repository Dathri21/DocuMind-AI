
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from app.services.document_processor import extract_document_text
from app.services.text_cleaner import clean_text


# Load environment variables from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")


# Initialize Gemini client
client = genai.Client(api_key=api_key)


def summarize_document(file_path: str) -> str:

    # Convert string path into Path object
    file_path = Path(file_path)

    # Extract document text
    extracted_text = extract_document_text(file_path)

    # Clean extracted text
    cleaned_text = clean_text(extracted_text)

    if not cleaned_text:
        raise ValueError("Document contains no readable text")

    # Create summarization prompt
    prompt = f"""
You are DocuMind AI, an intelligent document summarization assistant.

Summarize the following document.

Instructions:
1. Identify the main purpose of the document.
2. Highlight important topics and key information.
3. Include important numbers, dates and policies.
4. Use clear headings and bullet points.
5. Do not invent information.
6. Keep the summary concise but informative.

DOCUMENT CONTENT:
{cleaned_text}
"""

    # Generate summary using Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty summary")

    return response.text
