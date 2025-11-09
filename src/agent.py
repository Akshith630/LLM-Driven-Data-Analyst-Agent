"""
LLM-driven data analyst agent that generates and executes code.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from typing import Dict, Any, Optional, List, Tuple
import traceback

from src.llm_client import LLMClient
from src.data_loader import format_schema_info
from src.utils.safety import check_code_safety, sanitize_code
from src.utils.logging_utils import setup_logger

logger = setup_logger()


class DataAnalystAgent:
    """Agent that uses LLM to analyze data via natural language."""
    
    def __init__(self, llm_client: Optional[LLMClient] = None):
        """
        Initialize the data analyst agent.
        
        Args:
            llm_client: Optional LLMClient instance (creates default if None)
        """
        self.llm_client = llm_client or LLMClient()
        self.conversation_history: List[Dict[str, str]] = []
    
    def analyze(
        self,
        question: str,
        df: pd.DataFrame,
        max_retries: int = 2,
    ) -> Dict[str, Any]:
        """
        Analyze data based on a natural language question.
        
        Args:
            question: Natural language question about the data
            df: pandas DataFrame to analyze
            max_retries: Maximum number of retries if code generation/execution fails
            
        Returns:
            Dictionary containing:
                - success: bool
                - result: DataFrame, Series, scalar, or None
                - figure: Plotly figure or None
                - explanation: Natural language explanation
                - code: Generated code that was executed
                - error: Error message if failed
        """
        schema_info = format_schema_info(df)
        
        for attempt in range(max_retries + 1):
            try:
                # Generate code
                logger.info(f"Generating code for question: {question}")
                code = self.llm_client.generate_pandas_code(
                    question=question,
                    schema_info=schema_info,
                    conversation_history=self.conversation_history,
                )
                
                # Sanitize code
                code = sanitize_code(code)
                logger.debug(f"Generated code:\n{code}")
                
                # Check safety
                is_safe, safety_error = check_code_safety(code)
                if not is_safe:
                    logger.warning(f"Code failed safety check: {safety_error}")
                    if attempt < max_retries:
                        # Ask LLM to regenerate with safety feedback
                        question = f"{question} (Previous attempt failed safety check: {safety_error}. Please generate simpler, safer code.)"
                        continue
                    else:
                        return {
                            "success": False,
                            "result": None,
                            "figure": None,
                            "explanation": f"Generated code failed safety validation: {safety_error}",
                            "code": code,
                            "error": safety_error,
                        }
                
                # Execute code in restricted environment
                result, figure = self._execute_code(code, df)
                
                # Generate explanation
                result_summary = self._summarize_result(result, figure)
                explanation = self.llm_client.explain_result(
                    question=question,
                    result_summary=result_summary,
                    code_executed=code,
                )
                
                # Update conversation history
                self.conversation_history.append({"role": "user", "content": question})
                self.conversation_history.append({
                    "role": "assistant",
                    "content": f"Code executed successfully. Result: {result_summary}",
                })
                
                logger.info("Analysis completed successfully")
                return {
                    "success": True,
                    "result": result,
                    "figure": figure,
                    "explanation": explanation,
                    "code": code,
                    "error": None,
                }
                
            except Exception as e:
                error_msg = str(e)
                logger.error(f"Error during analysis (attempt {attempt + 1}): {error_msg}")
                logger.debug(traceback.format_exc())
                
                if attempt < max_retries:
                    # Retry with error context
                    question = f"{question} (Previous attempt failed with error: {error_msg}. Please fix the code.)"
                    continue
                else:
                    return {
                        "success": False,
                        "result": None,
                        "figure": None,
                        "explanation": f"Analysis failed: {error_msg}",
                        "code": code if 'code' in locals() else None,
                        "error": error_msg,
                    }
        
        return {
            "success": False,
            "result": None,
            "figure": None,
            "explanation": "Failed to generate valid code after multiple attempts.",
            "code": None,
            "error": "Max retries exceeded",
        }
    
    def _execute_code(self, code: str, df: pd.DataFrame) -> Tuple[Any, Optional[go.Figure]]:
        """
        Execute generated code in a restricted environment.
        
        Args:
            code: Python code to execute
            df: DataFrame to make available as 'df'
            
        Returns:
            Tuple of (result, figure)
        """
        # Create restricted namespace
        namespace = {
            "df": df.copy(),  # Use copy to avoid modifying original
            "pd": pd,
            "np": np,
            "px": px,
            "go": go,
            "result": None,
            "fig": None,
        }
        
        # Execute code
        exec(code, namespace)
        
        # Extract result and figure
        result = namespace.get("result")
        figure = namespace.get("fig")
        
        return result, figure
    
    def _summarize_result(self, result: Any, figure: Optional[go.Figure]) -> str:
        """
        Create a summary string of the result for LLM explanation.
        
        Args:
            result: Result from code execution
            figure: Optional Plotly figure
            
        Returns:
            Summary string
        """
        summary_parts = []
        
        if figure is not None:
            summary_parts.append("A visualization was created.")
        
        if result is None:
            summary_parts.append("No result variable was set.")
        elif isinstance(result, pd.DataFrame):
            summary_parts.append(
                f"DataFrame with {len(result)} rows and {len(result.columns)} columns: {list(result.columns)}"
            )
        elif isinstance(result, pd.Series):
            summary_parts.append(f"Series with {len(result)} values")
        elif isinstance(result, (int, float, np.number)):
            summary_parts.append(f"Scalar value: {result}")
        elif isinstance(result, (list, tuple)):
            summary_parts.append(f"List/tuple with {len(result)} items")
        else:
            summary_parts.append(f"Result type: {type(result).__name__}")
        
        return " ".join(summary_parts)
    
    def reset_conversation(self) -> None:
        """Reset conversation history."""
        self.conversation_history = []
        logger.info("Conversation history reset")

