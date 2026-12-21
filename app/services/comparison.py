
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from app.services.document_processor import extract_document_text
from app.services.text_cleaner import clean_text


# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")


# Initialize Gemini client
client = genai.Client(api_key=api_key)


def compare_documents(
    file_path_1: str,
    file_path_2: str
) -> str:

    # Convert file paths into Path objects
    file_path_1 = Path(file_path_1)
    file_path_2 = Path(file_path_2)

    # Extract text from both documents
    text_1 = extract_document_text(file_path_1)
    text_2 = extract_document_text(file_path_2)

    # Clean extracted text
    cleaned_text_1 = clean_text(text_1)
    cleaned_text_2 = clean_text(text_2)

    if not cleaned_text_1 or not cleaned_text_2:
        raise ValueError("One or both documents contain no readable text")

    # Create comparison prompt
    prompt = f"""
You are DocuMind AI, an intelligent document comparison assistant.

Compare the following two documents carefully.

DOCUMENT 1:
{cleaned_text_1}

DOCUMENT 2:
{cleaned_text_2}

Provide the comparison using these sections:

1. Overview
   Briefly explain what each document is about.

2. Similarities
   Identify information and topics common to both documents.

3. Key Differences
   Explain the important differences between the documents.

4. Changes in Numbers, Dates and Policies
   Highlight changes in figures, dates, rules and policies.
   Do not assume a change exists if the information is missing.

5. Unique Information
   Identify important information present in only one document.

6. Final Summary
   Give a concise overall comparison.

Important instructions:
- Use only the information provided in the documents.
- Do not invent or assume information.
- Clearly distinguish missing information from conflicting information.
- Use headings and bullet points.
"""

    # Generate comparison using Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty comparison")

    return response.text
