import pandas as pd
from typing import Any, Dict

def make_error(error_type: str, message: str, details: Dict[str, Any] | None = None) -> dict:
    """Helper to return standard structured error responses."""
    result = {
        "error": {
            "type": error_type,
            "message": message,
        }
    }
    if details:
        result["error"]["details"] = details
    return result

def row_to_dict(row: pd.Series) -> dict:
    """Convert a pandas Series to a plain dict, replacing NaN with None."""
    return {k: (None if pd.isna(v) else v) for k, v in row.items()}
