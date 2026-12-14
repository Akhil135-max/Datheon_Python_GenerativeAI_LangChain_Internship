import json


def parse_json_response(response: str) -> dict:
    """Parse a raw JSON object, optionally surrounded by a Markdown fence."""
    cleaned = response.strip()

    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if len(lines) < 3 or not lines[-1].strip().startswith("```"):
            raise ValueError("Malformed Markdown code fence.")
        cleaned = "\n".join(lines[1:-1]).strip()

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON response: {exc}") from exc

    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object.")

    return data
