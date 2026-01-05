"""
Demo data script - Prepopulate tasks for demonstration
[Task]: T-017
"""

import sys
sys.path.insert(0, 'src')

from task_manager import TaskManager
from ui import display_all_tasks, show_message


def create_demo_tasks():
    """Create demo tasks for presentation."""
    tm = TaskManager()
    
    # Add sample tasks
    tasks_data = [
        ("Complete Phase I submission", "Write code, test, and submit to Google Forms"),
        ("Study Kubernetes basics", "Watch tutorials on Minikube and kubectl"),
        ("Build portfolio website", ""),
        ("Read spec-driven development article", "From thenewstack.io"),
        ("Practice Claude Code", "Learn MCP and agent skills"),
    ]
    
    for title, description in tasks_data:
        tm.add_task(title, description)
    
    # Mark some as complete
    tm.toggle_complete(1)
    tm.toggle_complete(3)
    
    return tm


def main():
    """Display demo tasks."""
    show_message("Creating demo tasks...", "info")
    tm = create_demo_tasks()
    
    print("\n")
    tasks = tm.get_all_tasks()
    display_all_tasks(tasks)
    
    show_message(f"\n✓ Created {len(tasks)} demo tasks!", "success")
    show_message("These are sample tasks for demonstration purposes.", "info")


if __name__ == "__main__":
    main()
