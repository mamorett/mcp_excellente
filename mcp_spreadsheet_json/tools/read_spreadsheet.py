from mcp_spreadsheet_json.core.dataframe_loader import load_spreadsheet
from mcp_spreadsheet_json.core.path_utils import resolve_path
from mcp_spreadsheet_json.tools.utils import row_to_dict, make_error

def read_spreadsheet(
    path: str,
    sheet: str | None = None,
    header_row: int = 0,
    preview_rows: int = 5,
) -> dict:
    """Load spreadsheet metadata (columns, row count) and a preview of the first N rows.

    Returns a structured error dict if file loading fails.
    """
    try:
        resolved = resolve_path(path)
        df = load_spreadsheet(resolved, sheet=sheet, header_row=header_row)
        
        preview_limit = min(preview_rows, len(df))
        preview = [row_to_dict(df.iloc[i]) for i in range(preview_limit)]
        
        return {
            "columns": [str(c) for c in df.columns],
            "row_count": len(df),
            "preview": preview
        }
    except Exception as e:
        return make_error(type(e).__name__, str(e))
