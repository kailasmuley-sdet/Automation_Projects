import json
from pathlib import Path
from jsonschema import ValidationError, validate

SCHEMAS_DIR = Path(__file__).resolve().parent.parent / "schemas"


def assert_valid_schema(data: dict | list, schema_filename: str) -> None:
    """Validate a parsed JSON response against a schema in schemas/."""
    schema_path = SCHEMAS_DIR / schema_filename
    with schema_path.open("r", encoding="utf-8") as file:
        schema = json.load(file)

    try:
        validate(instance=data, schema=schema)
    except ValidationError as exc:
        field_path = ".".join(str(part) for part in exc.absolute_path) or "<root>"
        raise AssertionError(
            f"Schema validation failed for '{schema_filename}' at '{field_path}': {exc.message}"
        ) from exc