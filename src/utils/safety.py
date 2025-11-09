"""
Code safety utilities for validating LLM-generated code before execution.
"""

import ast
import re
from typing import List, Tuple


# Dangerous patterns to block
BLOCKED_PATTERNS = [
    r"import\s+os\b",
    r"import\s+sys\b",
    r"import\s+subprocess\b",
    r"import\s+requests\b",
    r"import\s+urllib\b",
    r"from\s+os\s+import",
    r"from\s+sys\s+import",
    r"from\s+subprocess\s+import",
    r"open\s*\(",
    r"__import__\s*\(",
    r"eval\s*\(",
    r"exec\s*\(",
    r"compile\s*\(",
    r"input\s*\(",
    r"raw_input\s*\(",
]

# Allowed imports
ALLOWED_IMPORTS = [
    "pandas",
    "numpy",
    "plotly",
    "plotly.express",
    "plotly.graph_objects",
]


def check_code_safety(code: str) -> Tuple[bool, str]:
    """
    Check if code is safe to execute.
    
    Args:
        code: Python code string to validate
        
    Returns:
        Tuple of (is_safe: bool, error_message: str)
    """
    # Check for blocked patterns
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, code, re.IGNORECASE):
            return False, f"Code contains blocked pattern: {pattern}"
    
    # Try to parse as AST
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"Syntax error in generated code: {str(e)}"
    
    # Check imports
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    return False, f"Import of '{alias.name}' is not allowed"
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in ALLOWED_IMPORTS:
                return False, f"Import from '{node.module}' is not allowed"
    
    # Check for dangerous function calls
    dangerous_functions = ["eval", "exec", "compile", "__import__", "open", "input"]
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in dangerous_functions:
                    return False, f"Call to dangerous function '{node.func.id}' is not allowed"
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in dangerous_functions:
                    return False, f"Call to dangerous method '{node.func.attr}' is not allowed"
    
    return True, ""


def sanitize_code(code: str) -> str:
    """
    Basic sanitization of code string.
    
    Args:
        code: Raw code string
        
    Returns:
        Sanitized code string
    """
    # Remove any leading/trailing whitespace
    code = code.strip()
    
    # Remove markdown code blocks if present
    if code.startswith("```python"):
        code = code[9:].strip()
    elif code.startswith("```"):
        code = code[3:].strip()
    
    if code.endswith("```"):
        code = code[:-3].strip()
    
    return code

