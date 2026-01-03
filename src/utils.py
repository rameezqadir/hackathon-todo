**Content for `src/utils.py`:**
```python
"""
Utility functions for the Todo Console App
[Task]: T-007
[From]: speckit.specify FR-3
"""

from typing import Tuple
from datetime import datetime


def validate_title(title: str) -> Tuple[bool, str]:
    """
    Validate task title.
    
    Args:
        title: The title string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Title cannot be empty"
    
    if len(title) > 200:
        return False, "Title must be 200 characters or less"
    
    return True, ""


def validate_description(description: str) -> Tuple[bool, str]:
    """
    Validate task description.
    
    Args:
        description: The description string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if len(description) > 1000:
        return False, "Description must be 1000 characters or less"
    
    return True, ""


def validate_id(task_id_str: str) -> Tuple[bool, int, str]:
    """
    Validate and parse task ID.
    
    Args:
        task_id_str: The ID string to validate
        
    Returns:
        Tuple of (is_valid, parsed_id, error_message)
    """
    try:
        task_id = int(task_id_str)
        if task_id < 1:
            return False, 0, "Task ID must be a positive number"
        return True, task_id, ""
    except ValueError:
        return False, 0, "Please enter a valid number"


def format_timestamp(dt: datetime) -> str:
    """
    Format datetime for display.
    
    Args:
        dt: Datetime object to format
        
    Returns:
        Formatted string
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S")
```

