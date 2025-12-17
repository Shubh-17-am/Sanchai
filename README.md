# Weather Query Application

A minimal weather query application with React frontend and FastAPI backend, featuring LangChain agent integration with OpenRouter LLM for natural language weather queries.

## Features

- 🌤️ Natural language weather queries
- 💬 Clean, modern chat interface
- 🤖 LangChain agent with tool calling
- 🔄 Real-time responses
- 🎨 Beautiful gradient UI with animations

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **LangChain** - LLM orchestration framework
- **OpenRouter** - LLM API gateway
- **Python 3.8+**

### Frontend
- **React** - UI library
- **Vite** - Build tool
- **Axios** - HTTP client

## Project Structure

```
Sanchai/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── tools.py             # LangChain weather tool
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment template
│   └── venv/                # Virtual environment
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main chat component
│   │   ├── App.css          # Styling
│   │   └── main.jsx         # Entry point
│   └── package.json         # Node dependencies
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- OpenRouter API key ([Get one here](https://openrouter.ai/))

### Quick Setup

Run the automated setup script:

```bash
chmod +x setup.sh
./setup.sh
```

### Manual Setup

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
```

5. Edit `.env` and add your OpenRouter API key:
```
OPENROUTER_API_KEY=your_api_key_here
```

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

### Start Backend Server

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

### Start Frontend Development Server

In a new terminal:

```bash
cd frontend
npm run dev
```

The frontend will run on `http://localhost:5173`

## Usage

1. Open your browser to `http://localhost:5173`
2. Type weather queries like:
   - "What's the weather in Pune?"
   - "How's the weather in Mumbai today?"
   - "Tell me the weather in Delhi"
3. The AI assistant will respond with weather information

## API Endpoints

### Backend API

- `GET /` - Health check
- `POST /chat` - Send chat message
  - Request: `{ "message": "What's the weather in Pune?" }`
  - Response: `{ "response": "Current weather in Pune: ..." }`

## Environment Variables

### Backend (.env)

```
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

## Notes

- The current implementation uses **mock weather data** for demonstration
- To use real weather data, integrate a weather API (e.g., OpenWeatherMap) in `backend/tools.py`
- The LangChain agent uses OpenRouter's free tier model by default
- CORS is configured to allow requests from `localhost:5173` and `localhost:3000`

## Troubleshooting

### Backend won't start
- Ensure virtual environment is activated
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify `.env` file exists with valid API key

### Frontend can't connect to backend
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify API URL in `frontend/src/App.jsx` matches backend URL

### Agent errors
- Verify OpenRouter API key is valid
- Check backend logs for detailed error messages
- Ensure you have internet connection for API calls

## License

MIT

## Author

Built for SanchAI Analytics Tech Assessment
