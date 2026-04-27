import uuid
import logging
from typing import Annotated

from fastapi import APIRouter, Depends, File, Query, UploadFile
from sqlmodel import Session

from app.config import AVAILABLE_MODELS, DEFAULT_MODEL
from app.db.session import get_session
from app.models.schemas import (
    InvoiceListResponse,
    InvoiceResponse,
    InvoiceUpdate,
    ModelsResponse,
)
from app.services.invoice_service import (
    delete_invoice,
    get_all_invoices,
    get_invoice_by_id,
    process_and_save_invoice,
    update_invoice,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/invoices", tags=["invoices"])
models_router = APIRouter(prefix="/models", tags=["models"])

SessionDep = Annotated[Session, Depends(get_session)]


# ---------------------------------------------------------------------------
# Models endpoint
# ---------------------------------------------------------------------------

@models_router.get(
    "",
    response_model=ModelsResponse,
    summary="List available Gemini models",
)
def list_models() -> ModelsResponse:
    return ModelsResponse(models=AVAILABLE_MODELS, default=DEFAULT_MODEL)


# ---------------------------------------------------------------------------
# Invoice endpoints
# ---------------------------------------------------------------------------

@router.post(
    "/process",
    response_model=InvoiceResponse,
    status_code=201,
    summary="Upload and process an invoice image or PDF",
    description=(
        "Accepts a JPG, PNG, WEBP, or PDF file of an invoice or receipt. "
        "Sends it to Gemini Vision for structured data extraction, "
        "persists the result to the database, and returns the full invoice object."
    ),
)
async def process_invoice(
    session: SessionDep,
    file: UploadFile = File(..., description="Invoice or receipt image (JPG/PNG/WEBP/PDF)"),
    model: str | None = Query(default=None, description="Gemini model to use for extraction"),
) -> InvoiceResponse:
    return await process_and_save_invoice(file=file, session=session, model_name=model)


@router.get(
    "",
    response_model=InvoiceListResponse,
    summary="List all processed invoices",
    description="Returns all invoices stored in the database, ordered by creation date descending.",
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


@router.put(
    "/{invoice_id}",
    response_model=InvoiceResponse,
    summary="Update an invoice",
    description="Update invoice fields and replace all line items.",
)
def update_invoice_endpoint(
    invoice_id: uuid.UUID,
    update_data: InvoiceUpdate,
    session: SessionDep,
) -> InvoiceResponse:
    return update_invoice(invoice_id=invoice_id, update_data=update_data, session=session)


@router.delete(
    "/{invoice_id}",
    status_code=204,
    summary="Delete an invoice",
    description="Delete an invoice, its line items, and the associated image file from disk.",
)
def delete_invoice_endpoint(invoice_id: uuid.UUID, session: SessionDep) -> None:
    delete_invoice(invoice_id=invoice_id, session=session)
