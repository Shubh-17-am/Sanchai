#!/bin/bash

echo "🚀 Setting up Weather Query Application..."

# Setup Backend
echo ""
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit backend/.env and add your OPENROUTER_API_KEY"
fi

cd ..

# Setup Frontend
echo ""
echo "📦 Setting up frontend..."
cd frontend

# Dependencies already installed, just verify
if [ ! -d "node_modules" ]; then
    echo "Installing Node dependencies..."
    npm install
fi

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "1. Get an OpenRouter API key from https://openrouter.ai/"
echo "2. Edit backend/.env and add your API key"
echo "3. Run the backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "4. In a new terminal, run the frontend: cd frontend && npm run dev"
echo ""
