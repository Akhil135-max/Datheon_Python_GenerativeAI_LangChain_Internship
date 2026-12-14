from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class InvoiceLineItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    description: str
    quantity: float | None
    unit_price: float | None
    amount: float | None


class Invoice(BaseModel):
    model_config = ConfigDict(extra="forbid")

    invoice_number: str | None
    seller_name: str | None
    buyer_name: str | None
    invoice_date: date | None
    due_date: date | None
    currency: str | None
    subtotal: float | None = Field(ge=0)
    tax_amount: float | None = Field(ge=0)
    total_amount: float | None = Field(ge=0)
    line_items: list[InvoiceLineItem]
