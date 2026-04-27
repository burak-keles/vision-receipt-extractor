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
    InvoiceUpdate,
)
from app.services.gemini_service import extract_invoice_data

logger = logging.getLogger(__name__)
settings = get_settings()

ALLOWED_MIME_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "application/pdf": ".pdf",
}


def _convert_pdf_to_image(pdf_path: Path) -> tuple[Path, str]:
    """Convert first page of a PDF to PNG. Returns (image_path, mime_type)."""
    try:
        from PIL import Image
        import io

        # Try pdf2image first (requires poppler)
        try:
            from pdf2image import convert_from_path
            images = convert_from_path(str(pdf_path), first_page=1, last_page=1, dpi=200)
            if images:
                png_path = pdf_path.with_suffix(".png")
                images[0].save(str(png_path), "PNG")
                pdf_path.unlink()  # remove original PDF
                return png_path, "image/png"
        except ImportError:
            pass

        # Fallback: try pypdf + pillow (limited PDF rendering)
        try:
            import pypdf
            reader = pypdf.PdfReader(str(pdf_path))
            page = reader.pages[0]
            # Extract images from PDF page
            for img_obj in page.images:
                img = Image.open(io.BytesIO(img_obj.data))
                png_path = pdf_path.with_suffix(".png")
                img.save(str(png_path), "PNG")
                pdf_path.unlink()
                return png_path, "image/png"
        except (ImportError, Exception):
            pass

        raise HTTPException(
            status_code=422,
            detail="PDF conversion failed. Please install pdf2image and poppler, or upload a JPG/PNG image directly."
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(
            status_code=422,
            detail=f"PDF processing error: {str(exc)}"
        ) from exc


async def process_and_save_invoice(
    file: UploadFile,
    session: Session,
    model_name: str | None = None,
) -> InvoiceResponse:
    """
    Full pipeline:
      1. Validate & persist the uploaded file to disk.
      2. Convert PDF to image if needed.
      3. Call Gemini Vision to extract structured data.
      4. Save Invoice + InvoiceItems to the database.
      5. Return the full InvoiceResponse.
    """
    # --- 1. Validate file type ---
    content_type = file.content_type or ""
    if content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type '{content_type}'. Allowed: JPEG, PNG, WEBP, PDF.",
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

    # --- 3. Convert PDF if needed ---
    effective_mime = content_type
    if content_type == "application/pdf":
        file_path, effective_mime = _convert_pdf_to_image(file_path)
        unique_filename = file_path.name  # updated to .png

    # --- 4. Extract data via Gemini ---
    extracted: ExtractedInvoice = await extract_invoice_data(
        file_path, effective_mime, model_name=model_name
    )

    # --- 5. Parse date ---
    try:
        invoice_date = date.fromisoformat(extracted.date)
    except ValueError:
        invoice_date = date.today()
        logger.warning(
            "Could not parse date '%s' from extraction, using today.", extracted.date
        )

    # --- 6. Persist to database ---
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

    for item_data in extracted.items:
        item = InvoiceItem(
            invoice_id=invoice.id,
            description=item_data.description,
            price=item_data.price,
        )
        session.add(item)

    session.commit()
    session.refresh(invoice)
    logger.info("Saved invoice %s to database.", invoice.id)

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


def update_invoice(
    invoice_id: uuid.UUID,
    update_data: InvoiceUpdate,
    session: Session,
) -> InvoiceResponse:
    """Update invoice fields and replace all line items."""
    invoice = session.get(Invoice, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found.")

    # Update main fields
    try:
        invoice.date = date.fromisoformat(update_data.date)
    except ValueError:
        raise HTTPException(status_code=422, detail=f"Invalid date format: '{update_data.date}'. Use YYYY-MM-DD.")

    invoice.vendor_name = update_data.vendor_name
    invoice.total_amount = update_data.total_amount
    invoice.tax_amount = update_data.tax_amount
    invoice.currency = update_data.currency

    # Delete existing items and replace with updated ones
    existing_items = session.exec(
        select(InvoiceItem).where(InvoiceItem.invoice_id == invoice_id)
    ).all()
    for existing in existing_items:
        session.delete(existing)
    session.flush()

    for item_data in update_data.items:
        new_item = InvoiceItem(
            invoice_id=invoice.id,
            description=item_data.description,
            price=item_data.price,
        )
        session.add(new_item)

    session.add(invoice)
    session.commit()
    session.refresh(invoice)
    logger.info("Updated invoice %s.", invoice.id)

    return InvoiceResponse.model_validate(invoice)


def delete_invoice(invoice_id: uuid.UUID, session: Session) -> None:
    """Delete invoice, its items, and the associated image file."""
    invoice = session.get(Invoice, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found.")

    # Explicitly delete child items first (SQLite does not enforce FK cascade by default)
    existing_items = session.exec(
        select(InvoiceItem).where(InvoiceItem.invoice_id == invoice_id)
    ).all()
    for item in existing_items:
        session.delete(item)
    session.flush()

    # Delete image file from disk (best-effort, don't fail if missing)
    try:
        image_path = Path(settings.upload_dir) / invoice.image_filename
        if image_path.exists():
            image_path.unlink()
            logger.info("Deleted image file: %s", image_path)
    except OSError as e:
        logger.warning("Could not delete image file: %s", e)

    session.delete(invoice)
    session.commit()
    logger.info("Deleted invoice %s from database.", invoice_id)
