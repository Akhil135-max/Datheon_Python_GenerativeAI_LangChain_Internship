from datetime import date

from app.schemas.invoice import Invoice
from app.schemas.resume import Resume


def test_invoice_schema_accepts_valid_data():
    invoice = Invoice(
        invoice_number="INV-001",
        seller_name="ABC Technologies",
        buyer_name="Rahul",
        invoice_date=date(2026, 12, 5),
        due_date=None,
        currency="INR",
        subtotal=10000,
        tax_amount=1800,
        total_amount=11800,
        line_items=[],
    )
    assert invoice.invoice_number == "INV-001"
    assert invoice.total_amount == 11800


def test_resume_schema_accepts_valid_data():
    resume = Resume(
        full_name="John Smith",
        email="john@example.com",
        phone=None,
        location=None,
        professional_summary=None,
        total_years_experience=3,
        skills=["Python", "SQL"],
        work_experience=[],
        education=[],
    )
    assert resume.full_name == "John Smith"
    assert "Python" in resume.skills
