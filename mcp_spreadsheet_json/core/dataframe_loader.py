import os
import pathlib
import pandas as pd
from mcp_spreadsheet_json.core.normalization import normalize_dataframe

def load_spreadsheet(
    path: str,
    sheet: str | None = None,
    header_row: int = 0,
    delimiter: str | None = None,
) -> pd.DataFrame:
    """Load and normalize a spreadsheet from CSV, XLSX, or XLS.

    Validates that the file exists and has a supported extension.
    Propagates exceptions to let the tools layer handle them.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    if not os.path.isfile(path):
        raise ValueError(f"Path is not a file: {path}")

    ext = pathlib.Path(path).suffix.lower()
    supported = {'.csv', '.xlsx', '.xls'}
    if ext not in supported:
        raise ValueError(f"Unsupported file extension '{ext}'. Supported: {', '.join(supported)}")

    if ext == '.csv':
        if delimiter is not None:
            df = pd.read_csv(path, header=header_row, sep=delimiter)
        else:
            df = pd.read_csv(path, header=header_row)
    else:
        sheet_name = sheet if sheet is not None else 0
        df = pd.read_excel(path, sheet_name=sheet_name, header=header_row)

    return normalize_dataframe(df)
