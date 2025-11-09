"""
Schema utilities for extracting and formatting DataFrame information.
"""

import pandas as pd
from typing import Dict, Any, List


def get_column_info(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Get detailed information about DataFrame columns.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Dictionary with column information including:
            - names: List of column names
            - dtypes: Dictionary of column types
            - null_counts: Dictionary of null counts per column
            - unique_counts: Dictionary of unique value counts per column
    """
    return {
        "names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "null_counts": df.isnull().sum().to_dict(),
        "unique_counts": df.nunique().to_dict(),
    }


def get_numeric_columns(df: pd.DataFrame) -> List[str]:
    """Get list of numeric column names."""
    return df.select_dtypes(include=["number"]).columns.tolist()


def get_categorical_columns(df: pd.DataFrame) -> List[str]:
    """Get list of categorical/string column names."""
    return df.select_dtypes(include=["object", "category"]).columns.tolist()


def get_datetime_columns(df: pd.DataFrame) -> List[str]:
    """Get list of datetime column names."""
    return df.select_dtypes(include=["datetime"]).columns.tolist()

