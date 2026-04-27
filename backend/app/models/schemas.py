import uuid
from datetime import date, datetime
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Gemini Extraction Schemas (used as Structured Output contract with the LLM)
# ---------------------------------------------------------------------------

class ExtractedItem(BaseModel):
    """A single line-item on an invoice / receipt."""
    description: str = Field(description="Short description of the product or service")
    price: float = Field(description="Price of the item in the invoice currency")


class ExtractedInvoice(BaseModel):
    """
    Strict schema that the Gemini model MUST return.
    All monetary values are in the currency specified by the `currency` field.
    """
    vendor_name: str = Field(description="Name of the vendor / merchant / issuer")
    date: str = Field(
        description="Invoice or receipt date in ISO 8601 format: YYYY-MM-DD"
    )
    total_amount: float = Field(description="Grand total including taxes")
    tax_amount: float = Field(description="Total tax / VAT amount (0 if not present)")
    currency: str = Field(description="ISO 4217 currency code, e.g. EUR, USD, CHF")
    items: list[ExtractedItem] = Field(
        description="List of individual line items on the invoice"
    )


# ---------------------------------------------------------------------------
# API Response Schemas
# ---------------------------------------------------------------------------

class InvoiceItemResponse(BaseModel):
    id: uuid.UUID
    description: str
    price: float

    model_config = {"from_attributes": True}


class InvoiceResponse(BaseModel):
    """Full invoice detail – returned after a successful upload/process."""
    id: uuid.UUID
    vendor_name: str
    date: date
    total_amount: float
    tax_amount: float
    currency: str
    image_filename: str
    original_filename: str
    created_at: datetime
    items: list[InvoiceItemResponse]

    model_config = {"from_attributes": True}


class InvoiceListItem(BaseModel):
    """Compact representation used in the dashboard table."""
    id: uuid.UUID
    vendor_name: str
    date: date
    total_amount: float
    currency: str
    original_filename: str
    created_at: datetime
    item_count: int = 0

    model_config = {"from_attributes": True}


class InvoiceListResponse(BaseModel):
    invoices: list[InvoiceListItem]
    total: int


# ---------------------------------------------------------------------------
# Update Schemas
# ---------------------------------------------------------------------------

class InvoiceItemUpdate(BaseModel):
    """Used in PUT /invoices/{id} to update or create a line item."""
    id: uuid.UUID | None = None  # None = new item to create
    description: str
    price: float


class InvoiceUpdate(BaseModel):
    """Request body for PUT /invoices/{id}."""
    vendor_name: str
    date: str  # YYYY-MM-DD
    total_amount: float
    tax_amount: float
    currency: str
    items: list[InvoiceItemUpdate]


# ---------------------------------------------------------------------------
# Models API Schema
# ---------------------------------------------------------------------------

class ModelsResponse(BaseModel):
    models: list[str]
    default: str


# ---------------------------------------------------------------------------
# Error Schema
# ---------------------------------------------------------------------------

class ErrorDetail(BaseModel):
    code: str
    message: str
    detail: str | None = None
