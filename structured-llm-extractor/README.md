# Structured LLM Extractor

A modular Python starter project that extracts structured invoice and resume
data from PDF or TXT files using the OpenAI Responses API and Pydantic.

## Requirements

- Python 3.10+
- An OpenAI API key

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your API key to `.env`.

## Run

```bash
python -m app.main --type invoice --file sample_invoice.pdf
python -m app.main --type resume --file sample_resume.pdf
```

Supported input formats: PDF and TXT. Scanned PDF OCR is not included.

## Tests

```bash
pytest -v
```

Schema tests do not call the OpenAI API.

## Notes

- `responses.parse()` uses the Pydantic model as the structured output format.
- Pydantic validates the parsed result locally.
- The JSON parser is a fallback utility for raw JSON text integrations.
- Review extracted values before using them for financial or hiring decisions.
