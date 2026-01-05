"""
Project validation script - Checks all requirements
"""

import os
import sys
from pathlib import Path


def check_file_exists(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✓ {description}")
        return True
    else:
        print(f"❌ {description} - MISSING: {filepath}")
        return False


def check_file_not_empty(filepath, description):
    """Check if a file exists and is not empty."""
    if not Path(filepath).exists():
        print(f"❌ {description} - MISSING: {filepath}")
        return False
    
    if Path(filepath).stat().st_size == 0:
        print(f"⚠️  {description} - EMPTY: {filepath}")
        return False
    
    print(f"✓ {description}")
    return True


def check_python_syntax(filepath):
    """Check if Python file has valid syntax."""
    try:
        with open(filepath, 'r') as f:
            compile(f.read(), filepath, 'exec')
        return True
    except SyntaxError as e:
        print(f"❌ Syntax error in {filepath}: {e}")
        return False


def main():
    """Run all validation checks."""
    print("=" * 60)
    print("Phase I Project Validation")
    print("=" * 60)
    print()
    
    all_passed = True
    
    # Check required files
    print("📁 Checking Required Files...")
    print("-" * 60)
    
    required_files = [
        ("README.md", "README documentation"),
        ("CLAUDE.md", "Claude instructions"),
        ("AGENTS.md", "Agent behavior rules"),
        ("speckit.constitution", "Project constitution"),
        ("speckit.specify", "Requirements specification"),
        ("speckit.plan", "Technical plan"),
        ("speckit.tasks", "Implementation tasks"),
        ("src/main.py", "Main application"),
        ("src/task_manager.py", "Task manager module"),
        ("src/ui.py", "UI module"),
        ("src/utils.py", "Utilities module"),
    ]
    
    for filepath, description in required_files:
        if not check_file_not_empty(filepath, description):
            all_passed = False
    
    print()
    
    # Check Python syntax
    print("🐍 Checking Python Syntax...")
    print("-" * 60)
    
    python_files = [
        "src/main.py",
        "src/task_manager.py",
        "src/ui.py",
        "src/utils.py",
    ]
    
    for filepath in python_files:
        if Path(filepath).exists():
            if check_python_syntax(filepath):
                print(f"✓ {filepath} - Valid syntax")
            else:
                all_passed = False
        else:
            print(f"❌ {filepath} - File not found")
            all_passed = False
    
    print()
    
    # Check for task references in code
    print("📝 Checking Task References in Code...")
    print("-" * 60)
    
    task_refs_found = 0
    for filepath in python_files:
        if Path(filepath).exists():
            with open(filepath, 'r') as f:
                content = f.read()
                if '[Task]:' in content or '[From]:' in content:
                    task_refs_found += 1
    
    if task_refs_found == len(python_files):
        print(f"✓ All Python files have task references")
    else:
        print(f"⚠️  Only {task_refs_found}/{len(python_files)} files have task references")
    
    print()
    
    # Check Git repository
    print("📦 Checking Git Repository...")
    print("-" * 60)
    
    if Path(".git").exists():
        print("✓ Git repository initialized")
        
        # Check for commits
        import subprocess
        try:
            result = subprocess.run(
                ["git", "rev-list", "--count", "HEAD"],
                capture_output=True,
                text=True
            )
            commit_count = int(result.stdout.strip())
            if commit_count > 0:
                print(f"✓ Repository has {commit_count} commit(s)")
            else:
                print("⚠️  No commits found")
        except:
            print("⚠️  Unable to check commit count")
        
        # Check for remote
        try:
            result = subprocess.run(
                ["git", "remote", "get-url", "origin"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                print(f"✓ Remote repository configured")
            else:
                print("⚠️  No remote repository configured")
        except:
            print("⚠️  Unable to check remote repository")
    else:
        print("❌ Git repository not initialized")
        all_passed = False
    
    print()
    
    # Check optional files
    print("📚 Checking Optional Files...")
    print("-" * 60)
    
    optional_files = [
        ("pyproject.toml", "Python project config"),
        ("test_app.py", "Automated tests"),
        ("TESTING.md", "Testing documentation"),
        (".gitignore", "Git ignore file"),
        ("run.sh", "Quick start script"),
    ]
    
    for filepath, description in optional_files:
        if Path(filepath).exists():
            print(f"✓ {description}")
        else:
            print(f"⚠️  {description} - Not found (optional)")
    
    print()
    
    # Summary
    print("=" * 60)
    if all_passed:
        print("✅ ALL REQUIRED CHECKS PASSED!")
        print()
        print("Your project is ready for submission.")
        print()
        print("Next steps:")
        print("1. Run tests: python3.13 test_app.py")
        print("2. Test application: cd src && python3.13 main.py")
        print("3. Record demo video (< 90 seconds)")
        print("4. Push to GitHub")
        print("5. Submit via form")
    else:
        print("❌ SOME CHECKS FAILED")
        print()
        print("Please fix the issues above before submitting.")
    print("=" * 60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
```

## Complete Execution Commands
