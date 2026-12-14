import argparse
import json

from app.pipeline.extractor import extract_invoice, extract_resume


def main():
    parser = argparse.ArgumentParser(
        description="Structured LLM Document Extractor"
    )
    parser.add_argument(
        "--type",
        required=True,
        choices=["invoice", "resume"],
        help="Type of document to extract",
    )
    parser.add_argument(
        "--file",
        required=True,
        help="Path to a PDF or TXT document",
    )
    args = parser.parse_args()

    try:
        if args.type == "invoice":
            result = extract_invoice(args.file)
        else:
            result = extract_resume(args.file)

        print(json.dumps(
            result.model_dump(mode="json"),
            indent=4,
            ensure_ascii=False,
        ))
    except Exception as exc:
        parser.exit(1, f"Extraction failed: {exc}\n")


if __name__ == "__main__":
    main()
