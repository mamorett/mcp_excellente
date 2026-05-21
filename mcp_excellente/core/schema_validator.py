from typing import Any, List, Dict
import jsonschema
from pydantic import ValidationError

def validate_with_jsonschema(data: Any, schema: dict) -> List[dict]:
    """Validate data against a JSON Schema using jsonschema Draft7Validator.

    Returns a list of error dictionaries containing 'path' and 'message'.
    Returns an empty list if validation passes.
    """
    validator = jsonschema.Draft7Validator(schema)
    errors = []
    for error in validator.iter_errors(data):
        path_parts = [str(p) for p in error.absolute_path]
        path_str = ".".join(path_parts) if path_parts else "$"
        errors.append({
            "path": path_str,
            "message": error.message
        })
    return errors

def validate_with_pydantic(data: List[dict], model_class: Any) -> List[dict]:
    """Validate a list of row dicts against a Pydantic model class.

    Returns a list of error dictionaries containing 'path' and 'message'.
    Returns an empty list if validation passes.
    """
    errors = []
    for item in data:
        try:
            model_class(**item)
        except ValidationError as exc:
            for e in exc.errors():
                loc = e.get("loc", ())
                path_str = str(loc[0]) if loc else "$"
                errors.append({
                    "path": path_str,
                    "message": e.get("msg", "")
                })
    return errors
