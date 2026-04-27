import logging
import uuid
from datetime import date
from pathlib import Path

from fastapi import HTTPException, UploadFile
from sqlmodel import Session, select

from app.config import get_settings
from app.models.db import Invoice, InvoiceItem
from app.models.schemas import (
    ExtractedInvoice,
    InvoiceListItem,
    InvoiceResponse,
)
from app.services.gemini_service import extract_invoice_data

logger = logging.getLogger(__name__)
settings = get_settings()

ALLOWED_MIME_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
}


async def process_and_save_invoice(
    file: UploadFile,
    session: Session,
) -> InvoiceResponse:
    """
    Full pipeline:
      1. Validate & persist the uploaded image to disk.
      2. Call Gemini Vision to extract structured data.
      3. Save Invoice + InvoiceItems to the database.
      4. Return the full InvoiceResponse.
    """
    # --- 1. Validate file type ---
    content_type = file.content_type or ""
    if content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type '{content_type}'. Allowed: JPEG, PNG, WEBP.",
        )

    # --- 2. Save file to disk ---
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    extension = ALLOWED_MIME_TYPES[content_type]
    unique_filename = f"{uuid.uuid4()}{extension}"
    file_path = upload_dir / unique_filename

    contents = await file.read()
    max_bytes = settings.max_upload_size_mb * 1024 * 1024
    if len(contents) > max_bytes:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum allowed size is {settings.max_upload_size_mb} MB.",
        )

    file_path.write_bytes(contents)
    logger.info("Saved uploaded file to %s", file_path)

    # --- 3. Extract data via Gemini ---
    extracted: ExtractedInvoice = await extract_invoice_data(file_path, content_type)

    # --- 4. Parse date ---
    try:
        invoice_date = date.fromisoformat(extracted.date)
    except ValueError:
        invoice_date = date.today()
        logger.warning(
            "Could not parse date '%s' from extraction, using today.", extracted.date
        )

    # --- 5. Persist to database ---
    invoice = Invoice(
        vendor_name=extracted.vendor_name,
        date=invoice_date,
        total_amount=extracted.total_amount,
        tax_amount=extracted.tax_amount,
        currency=extracted.currency,
        image_filename=unique_filename,
        original_filename=file.filename or unique_filename,
    )
    session.add(invoice)
    session.flush()  # get invoice.id before adding items

    items: list[InvoiceItem] = []
    for item_data in extracted.items:
        item = InvoiceItem(
            invoice_id=invoice.id,
            description=item_data.description,
            price=item_data.price,
        )
        session.add(item)
        items.append(item)

    session.commit()
    session.refresh(invoice)
    logger.info("Saved invoice %s to database.", invoice.id)

    # --- 6. Build response ---
    return InvoiceResponse.model_validate(invoice)


def get_all_invoices(session: Session) -> list[InvoiceListItem]:
    """Return all invoices as compact list items for the dashboard."""
    statement = select(Invoice).order_by(Invoice.created_at.desc())  # type: ignore[arg-type]
    invoices = session.exec(statement).all()

    result: list[InvoiceListItem] = []
    for inv in invoices:
        item = InvoiceListItem(
            id=inv.id,
            vendor_name=inv.vendor_name,
            date=inv.date,
            total_amount=inv.total_amount,
            currency=inv.currency,
            original_filename=inv.original_filename,
            created_at=inv.created_at,
            item_count=len(inv.items),
        )
        result.append(item)
    return result


def get_invoice_by_id(invoice_id: uuid.UUID, session: Session) -> InvoiceResponse:
    """Return a single invoice with all its items."""
    invoice = session.get(Invoice, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found.")
    return InvoiceResponse.model_validate(invoice)
