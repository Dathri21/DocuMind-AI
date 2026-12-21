
import os
import json
import re
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from app.services.document_processor import extract_document_text
from app.services.text_cleaner import clean_text


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")


client = genai.Client(api_key=api_key)


def extract_information(
    file_path: str,
    extraction_query: str
) -> dict:

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("Document file not found")

    if not extraction_query or not extraction_query.strip():
        raise ValueError("Extraction query cannot be empty")

    # Extract document text
    extracted_text = extract_document_text(file_path)

    if not extracted_text or not extracted_text.strip():
        raise ValueError("Document contains no readable text")

    cleaned_text = clean_text(extracted_text)

    if not cleaned_text or not cleaned_text.strip():
        raise ValueError("Document text is empty after cleaning")

    prompt = f"""
You are DocuMind AI, an accurate document information extraction system.

YOUR TASK:
Read the complete document and extract the information requested by the user.

DOCUMENT:
\"\"\"
{cleaned_text}
\"\"\"

USER EXTRACTION REQUEST:
{extraction_query}

IMPORTANT EXTRACTION RULES:

1. Carefully read the entire document before answering.
2. Understand the meaning of the requested field, not just exact keyword matches.
3. Recognize synonyms and related expressions.

   Examples:
   - annual_leaves means annual paid leave days or yearly vacation days.
   - sick_leaves means sick leave days.
   - public_holidays means the number of public holidays.
   - employee_name means the employee's full name.
   - joining_date means the employee's date of joining.

4. Search headings, paragraphs, tables and lists for relevant information.
5. Extract the exact value stated in the document.
6. For numerical fields, return the number as a JSON number, not as a string.
7. Do not return null if the requested information is clearly present using
   different wording.
8. Return null only when the requested information genuinely cannot be found.
9. Never invent values or use outside knowledge.
10. Preserve the requested field names in the JSON response.
11. Return valid JSON only. Do not include Markdown or explanations.

EXAMPLE:

If the user requests:
{{"annual_leaves": "number of annual paid leave days"}}

And the document states:
"Full-time employees receive 18 days of annual paid leave per calendar year."

Return:
{{"annual_leaves": 18}}

Now extract the requested information from the document.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature": 0,
            "response_mime_type": "application/json"
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty extraction result")

    result_text = response.text.strip()

    # Remove Markdown code fences if returned
    result_text = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        result_text,
        flags=re.IGNORECASE
    ).strip()

    try:
        result = json.loads(result_text)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Gemini returned invalid JSON: {error}"
        )

    if not isinstance(result, dict):
        raise ValueError("Extraction result must be a JSON object")

    return result
