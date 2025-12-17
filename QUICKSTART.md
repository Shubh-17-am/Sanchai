# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1️⃣ Get Your API Key

Visit [OpenRouter](https://openrouter.ai/) and sign up for a free account to get your API key.

### 2️⃣ Configure Environment

Edit `backend/.env` and add your API key:

```bash
OPENROUTER_API_KEY=your_api_key_here
```

### 3️⃣ Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4️⃣ Open Browser

Navigate to: **http://localhost:5173**

## 💬 Try These Queries

- "What's the weather in Pune?"
- "How's the weather in Mumbai today?"
- "Tell me the weather in Delhi"

## ⚠️ Troubleshooting

**Backend won't start?**
- Make sure you're in the `backend` directory
- Activate virtual environment: `source venv/bin/activate`
- Check `.env` file has your API key

**Frontend can't connect?**
- Ensure backend is running on port 8000
- Check browser console for errors

## 📚 Full Documentation

See [README.md](README.md) for complete documentation.
