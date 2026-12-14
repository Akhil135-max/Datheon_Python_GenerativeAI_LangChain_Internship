from pydantic import BaseModel

from app.utils.json_parser import parse_json_response


def validate_output(
    output: BaseModel | dict | str,
    schema: type[BaseModel],
) -> BaseModel:
    """Validate model output against the requested Pydantic schema."""
    if isinstance(output, str):
        output = parse_json_response(output)
    elif isinstance(output, BaseModel):
        output = output.model_dump(mode="python")

    return schema.model_validate(output)
