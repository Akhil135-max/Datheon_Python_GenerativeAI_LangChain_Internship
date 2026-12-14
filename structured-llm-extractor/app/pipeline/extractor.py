from app.ingestion.text_extractor import extract_text
from app.llm.generator import generate_structured_response
from app.prompts.invoice_prompt import build_invoice_prompt
from app.prompts.resume_prompt import build_resume_prompt
from app.schemas.invoice import Invoice
from app.schemas.resume import Resume
from app.validators.validator import validate_output


def extract_invoice(file_path: str) -> Invoice:
    document_text = extract_text(file_path)
    prompt = build_invoice_prompt(document_text)
    response = generate_structured_response(prompt, Invoice)
    return validate_output(response, Invoice)


def extract_resume(file_path: str) -> Resume:
    document_text = extract_text(file_path)
    prompt = build_resume_prompt(document_text)
    response = generate_structured_response(prompt, Resume)
    return validate_output(response, Resume)
