import json
from typing import Any
from mcp_spreadsheet_json.core.path_utils import resolve_path, ensure_directory
from mcp_spreadsheet_json.tools.utils import make_error

def write_json(
    data: Any,
    output_path: str,
    pretty: bool = True,
) -> dict:
    """Serialize data to JSON and write it to the specified file path.

    Creates parent directories automatically and handles serialization validation.
    """
    # 1. Validate that data is JSON-serializable
    try:
        if pretty:
            serialized = json.dumps(data, indent=2, ensure_ascii=False)
        else:
            serialized = json.dumps(data, ensure_ascii=False)
    except (TypeError, ValueError) as e:
        return make_error("SerializationError", f"Data is not JSON-serializable: {e}")

    # 2-4. Resolve, ensure directory, and write to file
    try:
        resolved = resolve_path(output_path)
        ensure_directory(resolved)
        
        with open(resolved, "w", encoding="utf-8") as f:
            f.write(serialized)
            
        return {
            "success": True,
            "path": resolved
        }
    except Exception as e:
        return make_error(type(e).__name__, str(e))
