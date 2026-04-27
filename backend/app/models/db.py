import uuid
from datetime import date, datetime
from typing import Optional
from sqlmodel import Field, Relationship, SQLModel


class InvoiceItemBase(SQLModel):
    description: str = Field(index=False)
    price: float


class InvoiceItem(InvoiceItemBase, table=True):
    __tablename__ = "invoice_items"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        index=True,
        nullable=False,
    )
    invoice_id: uuid.UUID = Field(
        foreign_key="invoices.id",
        nullable=False,
        ondelete="CASCADE",
    )

    invoice: Optional["Invoice"] = Relationship(back_populates="items")


class InvoiceBase(SQLModel):
    vendor_name: str = Field(index=True)
    date: date
    total_amount: float
    tax_amount: float
    currency: str = Field(max_length=10)
    image_filename: str
    original_filename: str


class Invoice(InvoiceBase, table=True):
    __tablename__ = "invoices"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        index=True,
        nullable=False,
    )
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)

    items: list[InvoiceItem] = Relationship(
        back_populates="invoice",
        cascade_delete=True,
    )
