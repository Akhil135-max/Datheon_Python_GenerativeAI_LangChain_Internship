INVOICE_EXAMPLES = [
    {
        "input": (
            "Invoice: INV-101\nSeller: ABC Technologies\n"
            "Buyer: Rahul Sharma\nDate: 2026-12-05\n"
            "Subtotal: 10000\nTax: 1800\nTotal: 11800 INR"
        ),
        "output": {
            "invoice_number": "INV-101",
            "seller_name": "ABC Technologies",
            "buyer_name": "Rahul Sharma",
            "invoice_date": "2026-12-05",
            "due_date": None,
            "currency": "INR",
            "subtotal": 10000,
            "tax_amount": 1800,
            "total_amount": 11800,
            "line_items": [],
        },
    }
]

RESUME_EXAMPLES = [
    {
        "input": (
            "John Smith, john@example.com. Python Developer. "
            "Skills: Python, SQL, FastAPI. "
            "ABC Technologies, Python Developer, 2022-2025. "
            "Bachelor of Computer Science, XYZ University."
        ),
        "output": {
            "full_name": "John Smith",
            "email": "john@example.com",
            "phone": None,
            "location": None,
            "professional_summary": None,
            "total_years_experience": 3,
            "skills": ["Python", "SQL", "FastAPI"],
            "work_experience": [
                {
                    "company": "ABC Technologies",
                    "job_title": "Python Developer",
                    "start_date": "2022",
                    "end_date": "2025",
                    "description": "",
                }
            ],
            "education": [
                {
                    "institution": "XYZ University",
                    "degree": "Bachelor of Computer Science",
                    "field_of_study": None,
                    "graduation_year": None,
                }
            ],
        },
    }
]
