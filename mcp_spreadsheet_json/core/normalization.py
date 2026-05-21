import re
import pandas as pd

def clean_string(val: str) -> str:
    """Clean unicode spaces and trim string."""
    if not isinstance(val, str):
        return val
    # Strip first
    val = val.strip()
    # Replace unicode whitespace characters (including non-breaking spaces, zero-width spaces, etc.) with regular space
    val = re.sub(r'[\s\u200b\u200c\u200d\ufeff\u2060]+', ' ', val)
    # Strip again
    return val.strip()

def normalize_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize a pandas DataFrame:
    1. Make a copy of df.
    2. For every object-dtype column: strip/normalize strings.
    3. Replace NaN / NaT with None.
    """
    df = df.copy()
    for col in df.columns:
        # Check if the column has object/string dtype
        if df[col].dtype == 'object' or pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].apply(lambda x: clean_string(x) if isinstance(x, str) else x)
            
    # Replace NaN and NaT with None
    df = df.where(pd.notna(df), None)
    return df
