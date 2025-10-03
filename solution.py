import re
import pandas as pd
from pandas.api.types import is_numeric_dtype

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    column_pattern = r'\s*([A-Za-z_]+)\s*'
    new_column_mask = re.fullmatch(rf'{column_pattern}', new_column)
    role_mask = re.fullmatch(rf'{column_pattern}([\-\+\*]){column_pattern}', role)

    if not new_column_mask or not role_mask:
        return pd.DataFrame([])

    df = df.copy()
    col1 = role_mask.group(1)
    op = role_mask.group(2)
    col2 = role_mask.group(3)
    new_col = new_column_mask.group(1)

    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame([])

    if new_col in df.columns:
        return pd.DataFrame([])

    if not is_numeric_dtype(df[col1]) or not is_numeric_dtype(df[col2]):
        return pd.DataFrame([])

    df[new_col] = df.eval(f"{col1} {op} {col2}")

    return df