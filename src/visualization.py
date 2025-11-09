"""
Visualization utilities for creating charts and plots.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from typing import Optional, Union, List


def create_bar_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
) -> go.Figure:
    """
    Create a bar chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Chart title
        color: Optional column name for color grouping
        
    Returns:
        Plotly figure object
    """
    if color:
        fig = px.bar(df, x=x, y=y, color=color, title=title)
    else:
        fig = px.bar(df, x=x, y=y, title=title)
    fig.update_layout(template="plotly_white")
    return fig


def create_line_chart(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
) -> go.Figure:
    """
    Create a line chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Chart title
        color: Optional column name for color grouping
        
    Returns:
        Plotly figure object
    """
    if color:
        fig = px.line(df, x=x, y=y, color=color, title=title)
    else:
        fig = px.line(df, x=x, y=y, title=title)
    fig.update_layout(template="plotly_white")
    return fig


def create_scatter_plot(
    df: pd.DataFrame,
    x: str,
    y: str,
    title: Optional[str] = None,
    color: Optional[str] = None,
    size: Optional[str] = None,
) -> go.Figure:
    """
    Create a scatter plot from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        title: Chart title
        color: Optional column name for color grouping
        size: Optional column name for point size
        
    Returns:
        Plotly figure object
    """
    if color and size:
        fig = px.scatter(df, x=x, y=y, color=color, size=size, title=title)
    elif color:
        fig = px.scatter(df, x=x, y=y, color=color, title=title)
    elif size:
        fig = px.scatter(df, x=x, y=y, size=size, title=title)
    else:
        fig = px.scatter(df, x=x, y=y, title=title)
    fig.update_layout(template="plotly_white")
    return fig


def create_histogram(
    df: pd.DataFrame,
    x: str,
    title: Optional[str] = None,
    bins: Optional[int] = None,
) -> go.Figure:
    """
    Create a histogram from DataFrame.
    
    Args:
        df: pandas DataFrame
        x: Column name for histogram
        title: Chart title
        bins: Number of bins
        
    Returns:
        Plotly figure object
    """
    fig = px.histogram(df, x=x, title=title, nbins=bins)
    fig.update_layout(template="plotly_white")
    return fig


def create_pie_chart(
    df: pd.DataFrame,
    names: str,
    values: str,
    title: Optional[str] = None,
) -> go.Figure:
    """
    Create a pie chart from DataFrame.
    
    Args:
        df: pandas DataFrame
        names: Column name for pie slice labels
        values: Column name for pie slice values
        title: Chart title
        
    Returns:
        Plotly figure object
    """
    fig = px.pie(df, names=names, values=values, title=title)
    fig.update_layout(template="plotly_white")
    return fig


def format_figure_for_streamlit(fig: go.Figure) -> go.Figure:
    """
    Format a Plotly figure for better display in Streamlit.
    
    Args:
        fig: Plotly figure
        
    Returns:
        Formatted figure
    """
    fig.update_layout(
        height=500,
        margin=dict(l=20, r=20, t=50, b=20),
        font=dict(size=12),
    )
    return fig

