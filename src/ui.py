**Content for `src/ui.py`:**
```python
"""
User Interface - Handle all user interactions and display
[Task]: T-008, T-009
[From]: speckit.specify FR-2, FR-4
"""

from typing import Dict, List, Tuple, Any
from utils import format_timestamp


# ANSI color codes
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'


def display_menu() -> None:
    """
    Display the main menu.
    
    [Task]: T-008
    """
    print(f"\n{Colors.HEADER}{Colors.BOLD}=== Todo Console App ==={Colors.ENDC}")
    print(f"{Colors.OKCYAN}Available commands:{Colors.ENDC}")
    print("  add              - Add a new task")
    print("  list             - List all tasks")
    print("  view         - View task details")
    print("  update       - Update a task")
    print("  complete     - Toggle task completion")
    print("  delete       - Delete a task")
    print("  help             - Show this menu")
    print("  exit             - Exit the application")
    print()


def display_all_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Display all tasks in a formatted list.
    
    [Task]: T-008
    [From]: speckit.specify US-2, FR-4
    
    Args:
        tasks: List of task dictionaries
    """
    if not tasks:
        show_message("No tasks found. Use 'add' to create your first task!", "info")
        return
    
    print(f"\n{Colors.BOLD}Your Tasks:{Colors.ENDC}")
    print("-" * 80)
    
    for task in tasks:
        status = f"{Colors.OKGREEN}✓{Colors.ENDC}" if task["completed"] else f"{Colors.WARNING}○{Colors.ENDC}"
        title = task["title"]
        task_id = task["id"]
        
        print(f"[{task_id}] {status} {title}")
        
        if task["description"]:
            print(f"    {Colors.OKCYAN}{task['description']}{Colors.ENDC}")
        
        print(f"    Created: {format_timestamp(task['created_at'])}")
        print()


def display_single_task(task: Dict[str, Any]) -> None:
    """
    Display detailed information for a single task.
    
    [Task]: T-008
    [From]: speckit.specify US-3, FR-4
    
    Args:
        task: Task dictionary
    """
    status_text = "Completed" if task["completed"] else "Incomplete"
    status_color = Colors.OKGREEN if task["completed"] else Colors.WARNING
    
    print(f"\n{Colors.BOLD}Task Details:{Colors.ENDC}")
    print("-" * 80)
    print(f"ID:          {task['id']}")
    print(f"Title:       {task['title']}")
    print(f"Description: {task['description'] or '(none)'}")
    print(f"Status:      {status_color}{status_text}{Colors.ENDC}")
    print(f"Created:     {format_timestamp(task['created_at'])}")
    print()


def get_user_command() -> str:
    """
    Get command from user.
    
    [Task]: T-009
    
    Returns:
        User's command as lowercase string
    """
    try:
        command = input(f"{Colors.OKBLUE}> {Colors.ENDC}").strip().lower()
        return command
    except (KeyboardInterrupt, EOFError):
        return "exit"


def get_task_input() -> Tuple[str, str]:
    """
    Collect task title and description from user.
    
    [Task]: T-009
    [From]: speckit.specify US-1
    
    Returns:
        Tuple of (title, description)
    """
    print(f"\n{Colors.BOLD}Create New Task{Colors.ENDC}")
    title = input("Title: ").strip()
    description = input("Description (optional): ").strip()
    return title, description


def get_task_id() -> int:
    """
    Get task ID from user.
    
    [Task]: T-009
    
    Returns:
        Task ID as integer
    """
    task_id_str = input("Task ID: ").strip()
    return int(task_id_str)


def get_update_input() -> Tuple[str, str]:
    """
    Get update values from user.
    
    [Task]: T-009
    [From]: speckit.specify US-4
    
    Returns:
        Tuple of (new_title, new_description)
    """
    print("Leave blank to keep current value")
    title = input("New title: ").strip()
    description = input("New description: ").strip()
    return title, description


def confirm_action(message: str) -> bool:
    """
    Ask user for yes/no confirmation.
    
    [Task]: T-009
    
    Args:
        message: Confirmation message to display
        
    Returns:
        True if user confirms, False otherwise
    """
    response = input(f"{message} (y/n): ").strip().lower()
    return response in ['y', 'yes']


def show_message(message: str, message_type: str = "info") -> None:
    """
    Display a colored message.
    
    [Task]: T-008
    
    Args:
        message: Message text
        message_type: Type of message (info, success, error, warning)
    """
    color_map = {
        "info": Colors.OKCYAN,
        "success": Colors.OKGREEN,
        "error": Colors.FAIL,
        "warning": Colors.WARNING
    }
    
    color = color_map.get(message_type, Colors.ENDC)
    print(f"{color}{message}{Colors.ENDC}")
```

