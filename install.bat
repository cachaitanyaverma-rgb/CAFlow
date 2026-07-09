@echo off
REM CAFlow Installation Script for Windows

echo 🚀 CAFlow Installation Starting...
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 3 is required
    exit /b 1
)
echo ✅ Python 3 found

REM Check Node
node --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Node.js not found
) else (
    echo ✅ Node.js found
)

REM Setup Backend
echo.
echo 📦 Setting up Python environment...
cd backend
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt

REM Create .env file
echo ⚙️  Creating configuration...
(
    echo DATABASE_URL=postgresql://caflow_user:caflow_password@localhost:5432/caflow_db
    echo SECRET_KEY=your-secret-key-change-in-production
    echo ALGORITHM=HS256
    echo ACCESS_TOKEN_EXPIRE_MINUTES=30
    echo DEBUG=True
) > .env

echo ✅ Backend setup complete

REM Setup Frontend
echo.
echo 📦 Setting up frontend...
cd ..\frontend
call npm install
echo NEXT_PUBLIC_API_URL=http://localhost:8000 > .env.local

echo ✅ Frontend setup complete
echo.
echo 🎉 Installation complete!
echo.
echo To start the application:
echo 1. Backend: cd backend && python main.py
echo 2. Frontend: cd frontend && npm run dev
echo.
echo 📖 For more info, see QUICKSTART.md
