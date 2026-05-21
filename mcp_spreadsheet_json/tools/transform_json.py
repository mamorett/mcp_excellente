from typing import Any
import pandas as pd
from mcp_spreadsheet_json.core.dataframe_loader import load_spreadsheet
from mcp_spreadsheet_json.core.path_utils import resolve_path
from mcp_spreadsheet_json.core.chunking import iterate_chunks
from mcp_spreadsheet_json.core.mapping_engine import apply_mapping
from mcp_spreadsheet_json.core.template_engine import render_template
from mcp_spreadsheet_json.tools.utils import row_to_dict, make_error

def transform_json(
    path: str,
    mapping: dict | None = None,
    template: str | None = None,
    output_mode: str = "array",
    sheet: str | None = None,
    chunk_size: int = 100,
) -> dict:
    """Transform spreadsheet rows into structured JSON using a mapping or Jinja2 template.

    Processes rows sequentially using chunking to manage memory.
    """
    if not mapping and not template:
        return make_error("ValidationError", "Either 'mapping' or 'template' must be provided.")
        
    if output_mode not in ("array", "object"):
        return make_error("ValidationError", f"Invalid output_mode '{output_mode}'. Must be 'array' or 'object'.")
        
    try:
        resolved = resolve_path(path)
        df = load_spreadsheet(resolved, sheet=sheet)
        
        results = []
        row_idx = 0
        
        for chunk in iterate_chunks(df, chunk_size=chunk_size):
            for _, row in chunk.iterrows():
                row_dict = row_to_dict(row)
                try:
                    if template is not None:
                        transformed = render_template(template, row_dict)
                    else:
                        transformed = apply_mapping(row_dict, mapping)
                    results.append(transformed)
                except Exception as inner_e:
                    # Provide details of which row failed
                    return make_error(
                        "TransformationError",
                        f"Failed to transform row at index {row_idx}: {inner_e}",
                        details={"row_index": row_idx, "row_data": row_dict}
                    )
                row_idx += 1
                
        if output_mode == "array":
            return {"data": results}
        else:
            # output_mode == "object"
            return {"data": {str(i): r for i, r in enumerate(results)}}
            
    except Exception as e:
        return make_error(type(e).__name__, str(e))
