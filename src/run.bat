@echo off
REM Quick start script for Windows users

echo Starting Todo Console App...
echo.

REM Check if WSL is available
wsl --version >nul 2>&1
if %errorlevel% neq 0 (
    echo WSL is not installed
    echo Please install WSL 2 first
    exit /b 1
)

REM Run the application in WSL
wsl bash -c "cd ~/projects/hackathon-todo-phase1 && ./run.sh"
