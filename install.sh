#!/bin/bash

# CAFlow Installation Script

echo "🚀 CAFlow Installation Starting..."

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required"
    exit 1
fi

echo "✅ Python 3 found"

# Check Node version
if ! command -v node &> /dev/null; then
    echo "⚠️  Node.js not found. Installing..."
    # Installation instructions
else
    echo "✅ Node.js found"
fi

# Check PostgreSQL
if ! command -v psql &> /dev/null; then
    echo "⚠️  PostgreSQL not found. Please install PostgreSQL 14+"
else
    echo "✅ PostgreSQL found"
fi

# Create virtual environment
echo "📦 Setting up Python environment..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env file
echo "⚙️  Creating configuration..."
cat > .env << EOF
DATABASE_URL=postgresql://caflow_user:caflow_password@localhost:5432/caflow_db
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
EOF

echo "✅ Backend setup complete"

# Setup frontend
echo "📦 Setting up frontend..."
cd ../frontend
npm install
echo 'NEXT_PUBLIC_API_URL=http://localhost:8000' > .env.local

echo "✅ Frontend setup complete"

echo ""
echo "🎉 Installation complete!"
echo ""
echo "To start the application:"
echo "1. Backend: cd backend && python main.py"
echo "2. Frontend: cd frontend && npm run dev"
echo ""
echo "📖 For more info, see QUICKSTART.md"
