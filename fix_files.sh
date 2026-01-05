#!/bin/bash

cd ~/projects/hackathon-todo-phase1/src

# Create utils.py
cat > utils.py << 'ENDOFFILE'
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
ENDOFFILE

# Create task_manager.py
cat > task_manager.py << 'ENDOFFILE'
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
ENDOFFILE

# Create ui.py
cat > ui.py << 'ENDOFFILE'
"""
User Interface - Handle all user interactions and display
[Task]: T-008, T-009
[From]: speckit.specify FR-2, FR-4
"""

from typing import Dict, List, Tuple, Any
from utils import format_timestamp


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
    """Display the main menu."""
    print(f"\n{Colors.HEADER}{Colors.BOLD}=== Todo Console App ==={Colors.ENDC}")
    print(f"{Colors.OKCYAN}Available commands:{Colors.ENDC}")
    print("  add              - Add a new task")
    print("  list             - List all tasks")
    print("  view <id>        - View task details")
    print("  update <id>      - Update a task")
    print("  complete <id>    - Toggle task completion")
    print("  delete <id>      - Delete a task")
    print("  help             - Show this menu")
    print("  exit             - Exit the application")
    print()


def display_all_tasks(tasks: List[Dict[str, Any]]) -> None:
    """Display all tasks in a formatted list."""
    if not tasks:
        show_message("No tasks found. Use 'add' to create your first task!", "info")
        return
    print(f"\n{Colors.BOLD}Your Tasks:{Colors.ENDC}")
    print("-" * 80)
    for task in tasks:
        status = f"{Colors.OKGREEN}✓{Colors.ENDC}" if task["completed"] else f"{Colors.WARNING}○{Colors.ENDC}"
        print(f"[{task['id']}] {status} {task['title']}")
        if task["description"]:
            print(f"    {Colors.OKCYAN}{task['description']}{Colors.ENDC}")
        print(f"    Created: {format_timestamp(task['created_at'])}")
        print()


def display_single_task(task: Dict[str, Any]) -> None:
    """Display detailed information for a single task."""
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
    """Get command from user."""
    try:
        command = input(f"{Colors.OKBLUE}> {Colors.ENDC}").strip().lower()
        return command
    except (KeyboardInterrupt, EOFError):
        return "exit"


def get_task_input() -> Tuple[str, str]:
    """Collect task title and description from user."""
    print(f"\n{Colors.BOLD}Create New Task{Colors.ENDC}")
    title = input("Title: ").strip()
    description = input("Description (optional): ").strip()
    return title, description


def get_update_input() -> Tuple[str, str]:
    """Get update values from user."""
    print("Leave blank to keep current value")
    title = input("New title: ").strip()
    description = input("New description: ").strip()
    return title, description


def confirm_action(message: str) -> bool:
    """Ask user for yes/no confirmation."""
    response = input(f"{message} (y/n): ").strip().lower()
    return response in ['y', 'yes']


def show_message(message: str, message_type: str = "info") -> None:
    """Display a colored message."""
    color_map = {
        "info": Colors.OKCYAN,
        "success": Colors.OKGREEN,
        "error": Colors.FAIL,
        "warning": Colors.WARNING
    }
    color = color_map.get(message_type, Colors.ENDC)
    print(f"{color}{message}{Colors.ENDC}")
ENDOFFILE

# Create main.py
cat > main.py << 'ENDOFFILE'
"""
Main Application - Entry point and command routing
[Task]: T-010 to T-015
[From]: speckit.plan §2.4
"""

from typing import List
from task_manager import TaskManager
from ui import display_menu, display_all_tasks, display_single_task
from ui import get_user_command, get_task_input, get_update_input
from ui import confirm_action, show_message
from utils import validate_title, validate_description, validate_id


class TodoApp:
    """Main application controller."""
    
    def __init__(self):
        """Initialize the application."""
        self.task_manager = TaskManager()
        self.running = True
    
    def handle_add(self) -> None:
        """Handle add command."""
        try:
            title, description = get_task_input()
            is_valid, error = validate_title(title)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            is_valid, error = validate_description(description)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            task = self.task_manager.add_task(title, description)
            show_message(f"✓ Task created successfully (ID: {task['id']})", "success")
            display_single_task(task)
        except Exception as e:
            show_message(f"Error creating task: {str(e)}", "error")
    
    def handle_list(self) -> None:
        """Handle list command."""
        tasks = self.task_manager.get_all_tasks()
        display_all_tasks(tasks)
    
    def handle_view(self, args: List[str]) -> None:
        """Handle view command."""
        if not args:
            show_message("Usage: view <id>", "error")
            return
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        display_single_task(task)
    
    def handle_update(self, args: List[str]) -> None:
        """Handle update command."""
        if not args:
            show_message("Usage: update <id>", "error")
            return
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        print("\nCurrent task:")
        display_single_task(task)
        new_title, new_description = get_update_input()
        title_to_update = None
        description_to_update = None
        if new_title:
            is_valid, error = validate_title(new_title)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            title_to_update = new_title
        if new_description:
            is_valid, error = validate_description(new_description)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            description_to_update = new_description
        if title_to_update or description_to_update:
            self.task_manager.update_task(task_id, title_to_update, description_to_update)
            show_message("✓ Task updated successfully", "success")
            updated_task = self.task_manager.get_task_by_id(task_id)
            display_single_task(updated_task)
        else:
            show_message("No changes made", "info")
    
    def handle_complete(self, args: List[str]) -> None:
        """Handle complete command."""
        if not args:
            show_message("Usage: complete <id>", "error")
            return
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        success = self.task_manager.toggle_complete(task_id)
        if success:
            updated_task = self.task_manager.get_task_by_id(task_id)
            status = "completed" if updated_task["completed"] else "incomplete"
            show_message(f"✓ Task marked as {status}", "success")
            display_single_task(updated_task)
    
    def handle_delete(self, args: List[str]) -> None:
        """Handle delete command."""
        if not args:
            show_message("Usage: delete <id>", "error")
            return
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        print("\nTask to delete:")
        display_single_task(task)
        if confirm_action("Are you sure you want to delete this task?"):
            success = self.task_manager.delete_task(task_id)
            if success:
                show_message("✓ Task deleted successfully", "success")
        else:
            show_message("Delete cancelled", "info")
    
    def route_command(self, command: str) -> None:
        """Route user command to appropriate handler."""
        parts = command.split()
        if not parts:
            return
        cmd = parts[0]
        args = parts[1:]
        if cmd == "add":
            self.handle_add()
        elif cmd == "list":
            self.handle_list()
        elif cmd == "view":
            self.handle_view(args)
        elif cmd == "update":
            self.handle_update(args)
        elif cmd == "complete":
            self.handle_complete(args)
        elif cmd == "delete":
            self.handle_delete(args)
        elif cmd == "help":
            display_menu()
        elif cmd == "exit":
            self.running = False
            show_message("Goodbye! 👋", "info")
        else:
            show_message(f"Unknown command: {cmd}. Type 'help' for available commands.", "error")
    
    def run(self) -> None:
        """Main application loop."""
        print("\n✨ Welcome to Todo Console App! ✨")
        display_menu()
        while self.running:
            try:
                command = get_user_command()
                if command:
                    self.route_command(command)
            except KeyboardInterrupt:
                print()
                self.running = False
                show_message("Goodbye! 👋", "info")
            except Exception as e:
                show_message(f"An error occurred: {str(e)}", "error")


def main():
    """Application entry point."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
ENDOFFILE

echo "✅ All files created successfully!"
echo ""
echo "Now run: python3.13 main.py"
