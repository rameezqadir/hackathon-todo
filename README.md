**Content for `README.md`:**
```markdown
# Todo Console App - Phase I

A simple command-line todo application built with Python 3.13+ using Spec-Driven Development.

## Features

- ✅ Add tasks with title and description
- ✅ List all tasks
- ✅ View individual task details
- ✅ Update task information
- ✅ Mark tasks as complete/incomplete
- ✅ Delete tasks
- ✅ Input validation
- ✅ Colored terminal output

## Prerequisites

- WSL 2 (for Windows users)
- Python 3.13+
- UV package manager

## Installation

1. Clone the repository:
```bash
git clone 
cd hackathon-todo-phase1
```

2. Ensure Python 3.13 is installed:
```bash
python3.13 --version
```

## Running the Application

```bash
# Navigate to src directory
cd src

# Run the application
python3.13 main.py
```

## Usage

### Available Commands

- `add` - Create a new task
- `list` - Display all tasks
- `view <id>` - Show details for a specific task
- `update <id>` - Modify an existing task
- `complete <id>` - Toggle task completion status
- `delete <id>` - Remove a task
- `help` - Show command list
- `exit` - Quit the application

### Example Session

```
> add
Title: Buy groceries
Description: Milk, eggs, bread

✓ Task created successfully (ID: 1)

> add
Title: Call dentist
Description: 

✓ Task created successfully (ID: 2)

> list

Your Tasks:
--------------------------------------------------------------------------------
[1] ○ Buy groceries
    Milk, eggs, bread
    Created: 2026-01-02 15:30:45

[2] ○ Call dentist
    Created: 2026-01-02 15:31:12

> complete 1
✓ Task marked as completed

> list

Your Tasks:
--------------------------------------------------------------------------------
[1] ✓ Buy groceries
    Milk, eggs, bread
    Created: 2026-01-02 15:30:45

[2] ○ Call dentist
    Created: 2026-01-02 15:31:12

> delete 2
Are you sure you want to delete this task? (y/n): y
✓ Task deleted successfully

> exit
Goodbye! 👋
```

## Project Structure

```
hackathon-todo-phase1/
├── src/
│   ├── main.py           # Application entry point
│   ├── task_manager.py   # Core task operations
│   ├── ui.py            # User interface functions
│   └── utils.py         # Validation utilities
├── specs/
│   ├── speckit.constitution  # Project principles
│   ├── speckit.specify      # Requirements
│   ├── speckit.plan        # Technical plan
│   └── speckit.tasks       # Implementation tasks
├── AGENTS.md            # AI agent instructions
├── CLAUDE.md            # Claude Code instructions
└── README.md            # This file
```

## Development Process

This project was built using **Spec-Driven Development** with:
1. Constitution defining principles and constraints
2. Specification outlining requirements and user stories
3. Plan detailing architecture and components
4. Tasks breaking down implementation steps
5. Implementation following the plan exactly

All code references its source specification using task IDs and spec sections.

## Testing

Manual testing checklist:

- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] List empty task list
- [ ] List multiple tasks
- [ ] View existing task
- [ ] View non-existent task (error handling)
- [ ] Update task title
- [ ] Update task description
- [ ] Update both title and description
- [ ] Mark task as complete
- [ ] Mark complete task as incomplete
- [ ] Delete task with confirmation (yes)
- [ ] Delete task with confirmation (no)
- [ ] Invalid ID handling
- [ ] Empty title validation
- [ ] Title length validation (>200 chars)
- [ ] Description length validation (>1000 chars)

## License

MIT

## Author

[Your Name]

## Submission

- Repository: [Your GitHub URL]
- Phase: Phase I
- Date: [Submission Date]
```

