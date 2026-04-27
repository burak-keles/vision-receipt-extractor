import uuid
import logging
from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile
from sqlmodel import Session

from app.db.session import get_session
from app.models.schemas import InvoiceListResponse, InvoiceResponse
from app.services.invoice_service import (
    get_all_invoices,
    get_invoice_by_id,
    process_and_save_invoice,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/invoices", tags=["invoices"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.post(
    "/process",
    response_model=InvoiceResponse,
    status_code=201,
    summary="Upload and process an invoice image",
    description=(
        "Accepts a JPG, PNG, or WEBP image of an invoice or receipt. "
        "Sends it to Gemini Vision for structured data extraction, "
        "persists the result to the database, and returns the full invoice object."
    ),
)
async def process_invoice(
    session: SessionDep,
    file: UploadFile = File(..., description="Invoice or receipt image (JPG/PNG/WEBP)"),
) -> InvoiceResponse:
    return await process_and_save_invoice(file=file, session=session)


@router.get(
    "",
    response_model=InvoiceListResponse,
    summary="List all processed invoices",
    description="Returns a paginated list of all invoices stored in the database, ordered by creation date descending.",
)
def list_invoices(session: SessionDep) -> InvoiceListResponse:
    invoices = get_all_invoices(session=session)
    return InvoiceListResponse(invoices=invoices, total=len(invoices))


@router.get(
    "/{invoice_id}",
    response_model=InvoiceResponse,
    summary="Get a single invoice by ID",
    description="Returns the full invoice detail including all line items.",
)
def get_invoice(invoice_id: uuid.UUID, session: SessionDep) -> InvoiceResponse:
    return get_invoice_by_id(invoice_id=invoice_id, session=session)
