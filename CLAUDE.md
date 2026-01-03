**Content for `CLAUDE.md`:**
```markdown
# Claude Code Instructions

## Project Context

This is Phase I of the "Evolution of Todo" hackathon project. It's a console-based todo application built using Spec-Driven Development.

## Important Files

- `AGENTS.md` - Contains full agent instructions and workflows
- `speckit.constitution` - Project principles and constraints
- `speckit.specify` - Requirements and user stories  
- `speckit.plan` - Architecture and technical approach
- `speckit.tasks` - Implementation task breakdown

## Development Guidelines

### Before Making Changes

1. Read relevant spec files first
2. Identify which task (T-XXX) you're implementing
3. Reference spec sections in code comments

### Code Standards

- Follow PEP 8 style guidelines
- Use type hints for all function signatures
- Add docstrings with [Task] and [From] references
- Maximum line length: 88 characters
- Use Python 3.13 features

### File Organization

```
src/
├── main.py           # Entry point, command routing
├── task_manager.py   # Core business logic
├── ui.py            # User interface functions
└── utils.py         # Validation helpers
```

### Running the Application

```bash
cd src
python3.13 main.py
```

### Testing Approach

Manual testing only for Phase I. Test:
- All CRUD operations
- Input validation
- Error handling
- Edge cases

## Spec-Driven Workflow

When implementing features:

1. **Specify** - Read requirements in `speckit.specify`
2. **Plan** - Review architecture in `speckit.plan`
3. **Task** - Find task details in `speckit.tasks`
4. **Implement** - Write code following the plan
5. **Reference** - Add task/spec references in comments

Example code comment:
```python
"""
Handle add command.

[Task]: T-011
[From]: speckit.specify US-1
"""
```

## Key Principles from Constitution

- Clean, readable code
- Single Responsibility Principle
- No external dependencies (stdlib only)
- Graceful error handling
- Clear user feedback

## Next Steps

If asked to extend functionality:
1. First update specs (constitution, specify, plan, tasks)
2. Then implement following the updated plan
3. Never improvise features without spec updates
```
