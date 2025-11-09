"""
Data loading and profiling utilities.
"""

import pandas as pd
from typing import Union, IO, Dict, Any
from pathlib import Path


def load_csv_to_df(path_or_buffer: Union[str, IO, Path]) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.
    
    Args:
        path_or_buffer: Path to CSV file or file-like object
        
    Returns:
        pandas DataFrame
        
    Raises:
        FileNotFoundError: If file path doesn't exist
        pd.errors.EmptyDataError: If CSV is empty
    """
    try:
        df = pd.read_csv(path_or_buffer)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path_or_buffer}")
    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty")
    except Exception as e:
        raise ValueError(f"Error loading CSV: {str(e)}")


def get_basic_profile(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Get basic profiling information about a DataFrame.
    
    Args:
        df: pandas DataFrame to profile
        
    Returns:
        Dictionary containing:
            - num_rows: Number of rows
            - num_columns: Number of columns
            - column_names: List of column names
            - dtypes: Dictionary mapping column names to data types
            - sample_data: First 5 rows as dictionary
            - memory_usage: Memory usage in bytes
    """
    profile = {
        "num_rows": len(df),
        "num_columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "sample_data": df.head(5).to_dict(orient="records"),
        "memory_usage": df.memory_usage(deep=True).sum(),
    }
    return profile


def format_schema_info(df: pd.DataFrame) -> str:
    """
    Format DataFrame schema information as a string for LLM prompts.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Formatted string describing the schema
    """
    profile = get_basic_profile(df)
    
    schema_lines = [
        f"DataFrame has {profile['num_rows']} rows and {profile['num_columns']} columns.",
        f"\nColumn names and types:",
    ]
    
    for col_name, dtype in profile["dtypes"].items():
        schema_lines.append(f"  - {col_name}: {dtype}")
    
    schema_lines.append(f"\nSample data (first 3 rows):")
    sample_df = df.head(3)
    schema_lines.append(sample_df.to_string())
    
    return "\n".join(schema_lines)

