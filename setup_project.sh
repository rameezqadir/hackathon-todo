chmod +x setup_project.sh
```

**Content for `setup_project.sh`:**
```bash
#!/bin/bash
# Complete project setup script

PROJECT_NAME="hackathon-todo-phase1"

echo "🚀 Setting up $PROJECT_NAME"
echo "============================"
echo ""

# Create main directory
echo "Creating project structure..."
mkdir -p $PROJECT_NAME
cd $PROJECT_NAME

# Create subdirectories
mkdir -p src specs .claude/commands

# Create Python files
touch src/__init__.py
touch src/main.py
touch src/task_manager.py
touch src/ui.py
touch src/utils.py

# Create spec files
touch speckit.constitution
touch speckit.specify
touch speckit.plan
touch speckit.tasks

# Create documentation
touch README.md
touch CLAUDE.md
touch AGENTS.md
touch TESTING.md

# Create config files
touch pyproject.toml
touch mypy.ini
touch .gitignore

# Create utility scripts
touch run.sh
touch run.bat
touch test_app.py
touch demo_data.py
touch prepare_submission.sh
touch setup_project.sh

# Make scripts executable
chmod +x run.sh
chmod +x prepare_submission.sh
chmod +x setup_project.sh

echo "✓ Project structure created"
echo ""
echo "Next steps:"
echo "1. Fill in all the files with provided content"
echo "2. Initialize git: git init"
echo "3. Run tests: python3.13 test_app.py"
echo "4. Run app: ./run.sh"
echo ""
echo "Project structure:"
tree -L 2 2>/dev/null || find . -type f -o -type d | grep -v "^\./\." | sort

echo ""
echo "✅ Setup complete!"
