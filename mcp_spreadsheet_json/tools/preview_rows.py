from mcp_spreadsheet_json.core.dataframe_loader import load_spreadsheet
from mcp_spreadsheet_json.core.path_utils import resolve_path
from mcp_spreadsheet_json.tools.utils import row_to_dict, make_error

def preview_rows(
    path: str,
    limit: int = 10,
    offset: int = 0,
    sheet: str | None = None,
) -> dict:
    """Return a paginated subset of rows from the spreadsheet.

    Useful for inspection, schema design, and mapping inference.
    """
    try:
        resolved = resolve_path(path)
        df = load_spreadsheet(resolved, sheet=sheet)
        
        # Guard offset and limit
        offset = max(0, offset)
        limit = max(0, limit)
        
        # Slice DataFrame
        df_slice = df.iloc[offset : offset + limit]
        
        rows = [row_to_dict(df_slice.iloc[i]) for i in range(len(df_slice))]
        return {"rows": rows}
    except Exception as e:
        return make_error(type(e).__name__, str(e))
