import logging
from pathlib import Path

from fastapi import HTTPException
from google import genai
from google.genai import types

from app.config import get_settings
from app.models.schemas import ExtractedInvoice

logger = logging.getLogger(__name__)

settings = get_settings()

EXTRACTION_PROMPT = """
You are a precise financial data extraction assistant.
Analyze the provided invoice or receipt image and extract all relevant information.

Return the data strictly according to the provided JSON schema.
- Use ISO 8601 format for dates (YYYY-MM-DD).
- Use ISO 4217 currency codes (e.g. EUR, USD, CHF, GBP).
- If a value is not present (e.g. tax), use 0.0.
- Extract ALL line items visible on the document.
- Do NOT add any explanation or text outside the JSON structure.
"""


def _get_client() -> genai.Client:
    """Initialize and return a configured Gemini Client."""
    if not settings.gemini_api_key:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is not configured. Please set it as an environment variable.",
        )
    return genai.Client(api_key=settings.gemini_api_key)


async def extract_invoice_data(image_path: Path, mime_type: str) -> ExtractedInvoice:
    """
    Send an image to Gemini Vision and extract structured invoice data.

    Args:
        image_path: Path to the uploaded image file on disk.
        mime_type: MIME type of the image (e.g. 'image/jpeg', 'image/png').

    Returns:
        ExtractedInvoice: Validated Pydantic model with extracted data.

    Raises:
        HTTPException: On API errors or validation failures.
    """
    try:
        client = _get_client()

        image_bytes = image_path.read_bytes()

        image_part = types.Part.from_bytes(data=image_bytes, mime_type=mime_type)

        logger.info(
            "Sending image to Gemini model '%s' for extraction...",
            settings.gemini_model_name,
        )

        response = client.models.generate_content(
            model=settings.gemini_model_name,
            contents=[EXTRACTION_PROMPT, image_part],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ExtractedInvoice,
            ),
        )

        if not response.text:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response. The image may be unreadable.",
            )

        extracted = ExtractedInvoice.model_validate_json(response.text)
        logger.info(
            "Successfully extracted invoice data for vendor: %s", extracted.vendor_name
        )
        return extracted

    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Gemini extraction failed: %s", exc)
        raise HTTPException(
            status_code=502,
            detail=f"AI extraction failed: {str(exc)}",
        ) from exc
