# 🚀 Quick Setup Guide

Your RAG project has been reorganized for better Git management! Here's how to get started:

## 📋 What Was Done

✅ **Reorganized folder structure** - Clean separation of source code vs. generated files  
✅ **Created comprehensive .gitignore** - Excludes all temporary/generated files  
✅ **Centralized configuration** - All paths managed in `config.py`  
✅ **Added Git helper scripts** - Easy setup and management  

## 🎯 Next Steps

### 1. Initialize Git Repository
```bash
git_setup.bat init
```

### 2. Add Remote Origin (if you have a GitHub/GitLab repo)
```bash
git remote add origin <your-repository-url>
git push -u origin main
```

### 3. Set Up Environment
1. Copy `env.example` to `.env`
2. Add your `GROQ_API_KEY` to `.env`
3. Install dependencies: `pip install -r requirements.txt`

### 4. Run the App
```bash
python run_app.py
```

## 📁 What's in Each Directory

- **`app/`** - Your source code (✅ commit to Git)
- **`data/`** - Document storage (❌ don't commit)
- **`external/`** - Tools like poppler, tesseract (❌ don't commit)
- **`store/`** - Vector databases (❌ don't commit)
- **`temp/`, `uploads/`, `sessions/`** - Temporary files (❌ don't commit)

## 🔧 Git Commands

- **Check status**: `git_setup.bat status`
- **Add files**: `git_setup.bat add`
- **Commit changes**: `git_setup.bat commit "your message"`

## 💡 Benefits

- **Clean Git history** - Only source code tracked
- **Easy collaboration** - Team members get clean repo
- **Organized development** - Clear file organization
- **Scalable structure** - Easy to add new features

## 🆘 Need Help?

- Check `PROJECT_STRUCTURE.md` for detailed structure
- Review `.gitignore` to see what's excluded
- Use `git_setup.bat` for common Git operations

Your project is now ready for professional Git management! 🎉
