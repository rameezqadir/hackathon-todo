chmod +x run.sh
```

**Content for `run.sh`:**
```bash
#!/bin/bash
# Quick start script for Todo Console App

echo "🚀 Starting Todo Console App..."
echo ""

# Check if Python 3.13 is available
if ! command -v python3.13 &> /dev/null; then
    echo "❌ Python 3.13 is not installed"
    echo "Please install Python 3.13 first"
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "src/main.py" ]; then
    echo "❌ main.py not found"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Run the application
cd src
python3.13 main.py
