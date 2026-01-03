**Content for `src/main.py`:**
```python
"""
Main Application - Entry point and command routing
[Task]: T-010 to T-015
[From]: speckit.plan §2.4
"""

from task_manager import TaskManager
from ui import (
    display_menu,
    display_all_tasks,
    display_single_task,
    get_user_command,
    get_task_input,
    get_task_id,
    get_update_input,
    confirm_action,
    show_message
)
from utils import validate_title, validate_description, validate_id


class TodoApp:
    """Main application controller."""
    
    def __init__(self):
        """Initialize the application."""
        self.task_manager = TaskManager()
        self.running = True
    
    def handle_add(self) -> None:
        """
        Handle add command.
        
        [Task]: T-011
        [From]: speckit.specify US-1
        """
        try:
            title, description = get_task_input()
            
            # Validate title
            is_valid, error = validate_title(title)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            
            # Validate description
            is_valid, error = validate_description(description)
            if not is_valid:
                show_message(f"Error: {error}", "error")
                return
            
            # Create task
            task = self.task_manager.add_task(title, description)
            
            show_message(f"✓ Task created successfully (ID: {task['id']})", "success")
            display_single_task(task)
            
        except Exception as e:
            show_message(f"Error creating task: {str(e)}", "error")
    
    def handle_list(self) -> None:
        """
        Handle list command.
        
        [Task]: T-012
        [From]: speckit.specify US-2
        """
        tasks = self.task_manager.get_all_tasks()
        display_all_tasks(tasks)
    
    def handle_view(self, args: List[str]) -> None:
        """
        Handle view command.
        
        [Task]: T-012
        [From]: speckit.specify US-3
        
        Args:
            args: Command arguments (should contain task ID)
        """
        if not args:
            show_message("Usage: view ", "error")
            return
        
        # Validate ID
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        
        # Get task
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        
        display_single_task(task)
    
    def handle_update(self, args: List[str]) -> None:
        """
        Handle update command.
        
        [Task]: T-013
        [From]: speckit.specify US-4
        
        Args:
            args: Command arguments (should contain task ID)
        """
        if not args:
            show_message("Usage: update ", "error")
            return
        
        # Validate ID
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        
        # Check if task exists
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        
        # Show current task
        print("\nCurrent task:")
        display_single_task(task)
        
        # Get new values
        new_title, new_description = get_update_input()
        
        # Validate new values if provided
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
        
        # Update task
        if title_to_update or description_to_update:
            self.task_manager.update_task(task_id, title_to_update, description_to_update)
            show_message("✓ Task updated successfully", "success")
            
            # Show updated task
            updated_task = self.task_manager.get_task_by_id(task_id)
            display_single_task(updated_task)
        else:
            show_message("No changes made", "info")
    
    def handle_complete(self, args: List[str]) -> None:
        """
        Handle complete command.
        
        [Task]: T-014
        [From]: speckit.specify US-5
        
        Args:
            args: Command arguments (should contain task ID)
        """
        if not args:
            show_message("Usage: complete ", "error")
            return
        
        # Validate ID
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        
        # Get task before toggle
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        
        # Toggle completion
        success = self.task_manager.toggle_complete(task_id)
        if success:
            # Get updated task
            updated_task = self.task_manager.get_task_by_id(task_id)
            status = "completed" if updated_task["completed"] else "incomplete"
            show_message(f"✓ Task marked as {status}", "success")
            display_single_task(updated_task)
    
    def handle_delete(self, args: List[str]) -> None:
        """
        Handle delete command.
        
        [Task]: T-015
        [From]: speckit.specify US-6
        
        Args:
            args: Command arguments (should contain task ID)
        """
        if not args:
            show_message("Usage: delete ", "error")
            return
        
        # Validate ID
        is_valid, task_id, error = validate_id(args[0])
        if not is_valid:
            show_message(f"Error: {error}", "error")
            return
        
        # Check if task exists
        task = self.task_manager.get_task_by_id(task_id)
        if not task:
            show_message(f"Task with ID {task_id} not found", "error")
            return
        
        # Show task and confirm
        print("\nTask to delete:")
        display_single_task(task)
        
        if confirm_action("Are you sure you want to delete this task?"):
            success = self.task_manager.delete_task(task_id)
            if success:
                show_message("✓ Task deleted successfully", "success")
        else:
            show_message("Delete cancelled", "info")
    
    def route_command(self, command: str) -> None:
        """
        Route user command to appropriate handler.
        
        [Task]: T-010
        
        Args:
            command: User's command string
        """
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
        """
        Main application loop.
        
        [Task]: T-010
        [From]: speckit.plan §2.4
        """
        print("\n✨ Welcome to Todo Console App! ✨")
        display_menu()
        
        while self.running:
            try:
                command = get_user_command()
                if command:
                    self.route_command(command)
            except KeyboardInterrupt:
                print()  # New line after ^C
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
```
