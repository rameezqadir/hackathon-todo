chmod +x prepare_submission.sh
```

**Content for `prepare_submission.sh`:**
```bash
#!/bin/bash
# Submission preparation script

echo "📦 Preparing Phase I Submission"
echo "================================"
echo ""

# Check if all required files exist
echo "✓ Checking required files..."
required_files=(
    "README.md"
    "CLAUDE.md"
    "AGENTS.md"
    "speckit.constitution"
    "speckit.specify"
    "speckit.plan"
    "speckit.tasks"
    "src/main.py"
    "src/task_manager.py"
    "src/ui.py"
    "src/utils.py"
)

missing_files=()
for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        missing_files+=("$file")
    fi
done

if [ ${#missing_files[@]} -ne 0 ]; then
    echo "❌ Missing required files:"
    printf '   - %s\n' "${missing_files[@]}"
    exit 1
fi
echo "  All required files present"
echo ""

# Run tests
echo "✓ Running automated tests..."
python3.13 test_app.py
if [ $? -ne 0 ]; then
    echo "❌ Tests failed! Fix issues before submitting."
    exit 1
fi
echo ""

# Check git status
echo "✓ Checking git repository..."
if [ ! -d ".git" ]; then
    echo "❌ Not a git repository. Run 'git init' first."
    exit 1
fi

# Check for uncommitted changes
if ! git diff-index --quiet HEAD --; then
    echo "⚠️  Warning: You have uncommitted changes"
    echo "   Run 'git add .' and 'git commit' before pushing"
fi
echo ""

# Count commits
commit_count=$(git rev-list --count HEAD)
echo "  Git commits: $commit_count"
echo ""

# Check remote
if git remote get-url origin &> /dev/null; then
    remote_url=$(git remote get-url origin)
    echo "  Remote URL: $remote_url"
else
    echo "⚠️  Warning: No remote repository configured"
    echo "   Add remote: git remote add origin "
fi
echo ""

# Display checklist
echo "📋 Submission Checklist"
echo "======================="
echo ""
echo "Before submitting, ensure:"
echo "  [ ] All tests pass (automated + manual)"
echo "  [ ] Code is committed to git"
echo "  [ ] Repository pushed to GitHub"
echo "  [ ] Repository is public"
echo "  [ ] README.md is complete"
echo "  [ ] Demo video recorded (< 90 seconds)"
echo "  [ ] Video shows all 5 features"
echo ""
echo "Submission Requirements:"
echo "  1. GitHub repository URL"
echo "  2. Demo video link (YouTube/Drive)"
echo "  3. WhatsApp number"
echo ""
echo "Submit at: https://forms.gle/KMKEKaFUD6ZX4UtY8"
echo ""
echo "✅ Preparation complete! Good luck! 🚀"
