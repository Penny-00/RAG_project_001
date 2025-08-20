@echo off
echo RAG Project Git Setup Helper
echo ============================

if "%1"=="init" (
    echo Initializing Git repository...
    git init
    echo Adding source files...
    git add app/ config.py requirements.txt README.md PROJECT_STRUCTURE.md run_app.py streamlit_app.py setup_permanent_path.bat env.example
    echo Adding .gitignore...
    git add .gitignore
    echo Creating initial commit...
    git commit -m "Initial commit: RAG project structure"
    echo Git repository initialized successfully!
    echo.
    echo Next steps:
    echo 1. Add your remote origin: git remote add origin <your-repo-url>
    echo 2. Push to remote: git push -u origin main
    echo.
) else if "%1"=="status" (
    echo Checking Git status...
    git status
) else if "%1"=="add" (
    echo Adding source files to Git...
    git add app/ config.py requirements.txt README.md PROJECT_STRUCTURE.md run_app.py streamlit_app.py setup_permanent_path.bat env.example .gitignore
    echo Files added successfully!
) else if "%1"=="commit" (
    if "%2"=="" (
        echo Committing changes...
        git commit -m "Update RAG project"
    ) else (
        echo Committing with message: %2
        git commit -m "%2"
    )
) else (
    echo Usage: git_setup.bat [command]
    echo.
    echo Commands:
    echo   init     - Initialize Git repository and make first commit
    echo   status   - Check Git status
    echo   add      - Add source files to Git staging
    echo   commit   - Commit staged changes
    echo   commit "message" - Commit with custom message
    echo.
    echo Example: git_setup.bat init
)
