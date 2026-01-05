"""
Task Manager - Core business logic for task operations
[Task]: T-001 to T-006
[From]: speckit.specify FR-1, speckit.plan §2.1
"""

from typing import Dict, List, Optional, Any
from datetime import datetime


class TaskManager:
    """Manages in-memory task storage and operations."""
    
    def __init__(self):
        """Initialize the task manager."""
        self.tasks: List[Dict[str, Any]] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: str = "") -> Dict[str, Any]:
        """Create a new task."""
        task = {
            "id": self.next_id,
            "title": title.strip(),
            "description": description.strip(),
            "completed": False,
            "created_at": datetime.now()
        }
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Retrieve all tasks."""
        return self.tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a specific task by ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Update an existing task."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        if title is not None:
            task["title"] = title.strip()
        if description is not None:
            task["description"] = description.strip()
        return True
    
    def toggle_complete(self, task_id: int) -> bool:
        """Toggle task completion status."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        task["completed"] = not task["completed"]
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task."""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                self.tasks.pop(i)
                return True
        return False
