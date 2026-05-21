import pandas as pd
from typing import Generator

def iterate_chunks(df: pd.DataFrame, chunk_size: int = 100) -> Generator[pd.DataFrame, None, None]:
    """Yield successive slices of the DataFrame.

    For an empty DataFrame, yields nothing.
    """
    if df.empty or chunk_size <= 0:
        return
    for i in range(0, len(df), chunk_size):
        yield df.iloc[i : i + chunk_size]
