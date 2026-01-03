**Content for `src/task_manager.py`:**
```python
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
        """
        Create a new task.
        
        [Task]: T-002
        [From]: speckit.specify US-1
        
        Args:
            title: Task title (required)
            description: Task description (optional)
            
        Returns:
            The created task dictionary
        """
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
        """
        Retrieve all tasks.
        
        [Task]: T-003
        [From]: speckit.specify US-2
        
        Returns:
            List of all tasks
        """
        return self.tasks.copy()
    
    def get_task_by_id(self, task_id: int) -> Optional[Dict[str, Any]]:
        """
        Retrieve a specific task by ID.
        
        [Task]: T-003
        [From]: speckit.specify US-3
        
        Args:
            task_id: The task ID to find
            
        Returns:
            Task dictionary if found, None otherwise
        """
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def update_task(
        self, 
        task_id: int, 
        title: Optional[str] = None, 
        description: Optional[str] = None
    ) -> bool:
        """
        Update an existing task.
        
        [Task]: T-004
        [From]: speckit.specify US-4
        
        Args:
            task_id: The task ID to update
            title: New title (optional)
            description: New description (optional)
            
        Returns:
            True if task was updated, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        if title is not None:
            task["title"] = title.strip()
        
        if description is not None:
            task["description"] = description.strip()
        
        return True
    
    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle task completion status.
        
        [Task]: T-005
        [From]: speckit.specify US-5
        
        Args:
            task_id: The task ID to toggle
            
        Returns:
            True if toggled, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False
        
        task["completed"] = not task["completed"]
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.
        
        [Task]: T-006
        [From]: speckit.specify US-6
        
        Args:
            task_id: The task ID to delete
            
        Returns:
            True if deleted, False if not found
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                self.tasks.pop(i)
                return True
        return False
```
