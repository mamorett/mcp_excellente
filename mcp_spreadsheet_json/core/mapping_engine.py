from typing import Any
from mcp_spreadsheet_json.core.json_builder import set_nested_value

def apply_mapping(row: dict, mapping: dict) -> dict:
    """Apply mapping to a single row to construct a structured dictionary.

    Supports dotted paths for keys, column lookups for values,
    and {"__constant__": value} for constant values.
    """
    result = {}
    for mapping_key, mapping_value in mapping.items():
        if isinstance(mapping_value, dict) and "__constant__" in mapping_value:
            val = mapping_value["__constant__"]
        else:
            if mapping_value not in row:
                continue
            val = row[mapping_value]
            
        set_nested_value(result, mapping_key, val)
    return result
