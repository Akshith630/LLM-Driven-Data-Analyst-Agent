"""
LLM client for interacting with OpenAI API.
"""

from typing import List, Dict, Optional
from openai import OpenAI
from src.config import Config
from src.utils.logging_utils import setup_logger

logger = setup_logger()


class LLMClient:
    """Client for interacting with OpenAI models."""
    
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize LLM client.
        
        Args:
            api_key: OpenAI API key (defaults to Config.OPENAI_API_KEY)
            model: Model name (defaults to Config.OPENAI_MODEL)
        """
        self.api_key = api_key or Config.OPENAI_API_KEY
        self.model = model or Config.OPENAI_MODEL
        self.client = OpenAI(api_key=self.api_key)
        
    def generate_pandas_code(
        self,
        question: str,
        schema_info: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
    ) -> str:
        """
        Generate pandas code to answer a natural language question.
        
        Args:
            question: Natural language question about the data
            schema_info: Formatted schema information about the DataFrame
            conversation_history: Optional list of previous messages for context
            
        Returns:
            Generated Python code as string
        """
        system_prompt = """You are an expert data analyst assistant. Your task is to generate Python/Pandas code to answer questions about tabular data.

IMPORTANT RULES:
1. The DataFrame variable is ALWAYS named `df` - do not use any other name
2. Only use pandas, numpy, and plotly libraries
3. Do NOT use file I/O operations (open, read_csv, etc.)
4. Do NOT use network operations (requests, urllib, etc.)
5. Do NOT use system operations (os, subprocess, etc.)
6. Generate ONLY the code needed to answer the question - no explanations in the code
7. If the question asks for a visualization, use plotly.express or plotly.graph_objects
8. Store plots in a variable named `fig` if creating visualizations
9. Return the result in a variable named `result` (can be a DataFrame, Series, scalar, or figure)
10. Keep the code concise and focused

Your response should be ONLY the Python code, wrapped in ```python code blocks if needed, but I'll extract just the code."""

        user_prompt = f"""Schema Information:
{schema_info}

User Question: {question}

Generate Python/Pandas code to answer this question. Remember:
- Use `df` as the DataFrame variable
- Store the final result in `result`
- If creating a plot, store it in `fig`
- Return ONLY the code, no explanations"""

        messages = [{"role": "system", "content": system_prompt}]
        
        # Add conversation history if provided
        if conversation_history:
            max_history = Config.MAX_CONVERSATION_HISTORY
            messages.extend(conversation_history[-max_history:])
        
        messages.append({"role": "user", "content": user_prompt})
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=Config.OPENAI_TEMPERATURE,
                max_tokens=2000,
            )
            
            code = response.choices[0].message.content.strip()
            logger.info("Generated code successfully")
            return code
            
        except Exception as e:
            logger.error(f"Error generating code: {str(e)}")
            raise Exception(f"Failed to generate code: {str(e)}")
    
    def explain_result(
        self,
        question: str,
        result_summary: str,
        code_executed: Optional[str] = None,
    ) -> str:
        """
        Generate a natural language explanation of the analysis result.
        
        Args:
            question: Original user question
            result_summary: Summary of the result (e.g., "DataFrame with 5 rows", "Scalar: 1234.56")
            code_executed: Optional code that was executed
            
        Returns:
            Natural language explanation
        """
        system_prompt = """You are a helpful data analyst assistant. Explain analysis results in clear, natural language.
Keep explanations concise (2-3 sentences) and focus on what the result means for the user."""

        user_prompt = f"""User Question: {question}

Result Summary: {result_summary}
{f'Code Executed: {code_executed}' if code_executed else ''}

Provide a brief, clear explanation of what this result means."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.5,  # Lower temperature for more consistent explanations
                max_tokens=300,
            )
            
            explanation = response.choices[0].message.content.strip()
            return explanation
            
        except Exception as e:
            logger.error(f"Error generating explanation: {str(e)}")
            return "Analysis completed successfully."

