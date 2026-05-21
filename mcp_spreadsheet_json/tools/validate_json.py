from typing import Union, List, Dict, Any
from mcp_spreadsheet_json.core.schema_validator import validate_with_jsonschema
from mcp_spreadsheet_json.tools.utils import make_error

def validate_json(
    data: Union[dict, list],
    schema: dict,
) -> dict:
    """Validate a JSON object or array against a JSON Schema.

    Returns a dict with 'valid' (bool) and 'errors' (list of dicts).
    """
    try:
        errors = validate_with_jsonschema(data, schema)
        if not errors:
            return {
                "valid": True,
                "errors": []
            }
        else:
            return {
                "valid": False,
                "errors": errors
            }
    except Exception as e:
        return make_error(type(e).__name__, str(e))
