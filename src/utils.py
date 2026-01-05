"""
Utility functions for the Todo Console App
[Task]: T-007
[From]: speckit.specify FR-3
"""

from typing import Tuple
from datetime import datetime


def validate_title(title: str) -> Tuple[bool, str]:
    """Validate task title."""
    if not title or not title.strip():
        return False, "Title cannot be empty"
    if len(title) > 200:
        return False, "Title must be 200 characters or less"
    return True, ""


def validate_description(description: str) -> Tuple[bool, str]:
    """Validate task description."""
    if len(description) > 1000:
        return False, "Description must be 1000 characters or less"
    return True, ""


def validate_id(task_id_str: str) -> Tuple[bool, int, str]:
    """Validate and parse task ID."""
    try:
        task_id = int(task_id_str)
        if task_id < 1:
            return False, 0, "Task ID must be a positive number"
        return True, task_id, ""
    except ValueError:
        return False, 0, "Please enter a valid number"


def format_timestamp(dt: datetime) -> str:
    """Format datetime for display."""
    return dt.strftime("%Y-%m-%d %H:%M:%S")
