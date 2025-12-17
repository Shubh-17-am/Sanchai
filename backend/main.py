"""
FastAPI backend for weather query application.
Integrates LangChain with OpenRouter for natural language processing.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_structured_chat_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
import os

from tools import get_weather

# Load environment variables
load_dotenv()

app = FastAPI(title="Weather Query API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


# Initialize LangChain components
def create_agent():
    """Create and configure the LangChain agent with OpenRouter."""
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not found in environment variables")
    
    model = os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.1-8b-instruct:free")
    
    # Initialize ChatOpenAI with OpenRouter
    llm = ChatOpenAI(
        model=model,
        openai_api_key=api_key,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.7,
    )
    
    # Define tools
    tools = [get_weather]
    
    # Create prompt template for structured chat
    system_message = """Respond to the human as helpfully and accurately as possible. You have access to the following tools:

{tools}

Use a json blob to specify a tool by providing an action key (tool name) and an action_input key (tool input).

Valid "action" values: "Final Answer" or {tool_names}

Provide only ONE action per $JSON_BLOB, as shown:

```
{{
  "action": $TOOL_NAME,
  "action_input": $INPUT
}}
```

Follow this format:

Question: input question to answer
Thought: consider previous and subsequent steps
Action:
```
$JSON_BLOB
```
Observation: action result
... (repeat Thought/Action/Observation N times)
Thought: I know what to respond
Action:
```
{{
  "action": "Final Answer",
  "action_input": "Final response to human"
}}
```"""

    human_message = """{input}

{agent_scratchpad}

(reminder to respond in a JSON blob no matter what)"""

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_message),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", human_message),
    ])
    
    # Create agent
    agent = create_structured_chat_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        verbose=True, 
        handle_parsing_errors=True,
        max_iterations=3
    )
    
    return agent_executor


# Initialize agent at startup
try:
    agent_executor = create_agent()
except Exception as e:
    print(f"Warning: Could not initialize agent: {e}")
    agent_executor = None


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "Weather Query API is running"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process user chat messages and return AI-generated responses.
    Uses LLM agent when available, falls back to direct tool usage on errors.
    
    Args:
        request: ChatRequest containing the user's message
        
    Returns:
        ChatResponse with the AI's response
    """
    # Fallback function to extract city and get weather directly
    def get_weather_fallback(message: str) -> str:
        """Extract city name and return weather directly without LLM."""
        import re
        
        # Common patterns to extract city names
        patterns = [
            r"weather in ([A-Za-z\s]+)",
            r"weather of ([A-Za-z\s]+)",
            r"weather at ([A-Za-z\s]+)",
            r"weather for ([A-Za-z\s]+)",
            r"in ([A-Za-z\s]+)",
        ]
        
        city = None
        for pattern in patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                city = match.group(1).strip()
                break
        
        if city:
            # Import and use the weather tool directly
            from tools import get_weather
            weather_result = get_weather.invoke({"city": city})
            return weather_result
        else:
            return "I can help you check the weather! Please specify a city name, for example: 'What's the weather in London?'"
    
    # Try using the LLM agent first
    if agent_executor:
        try:
            # Invoke the agent with the user's message
            result = agent_executor.invoke({"input": request.message})
            
            # Extract the output
            response_text = result.get("output", "I'm sorry, I couldn't process that request.")
            
            return ChatResponse(response=response_text)
            
        except Exception as e:
            error_msg = str(e)
            print(f"LLM Error: {error_msg}")
            
            # Check if it's a rate limiting or provider error
            if "429" in error_msg or "rate" in error_msg.lower() or "provider" in error_msg.lower():
                print("LLM temporarily unavailable, using fallback method...")
                fallback_response = get_weather_fallback(request.message)
                return ChatResponse(response=fallback_response)
            else:
                # For other errors, try fallback anyway
                print("Error occurred, attempting fallback method...")
                try:
                    fallback_response = get_weather_fallback(request.message)
                    return ChatResponse(response=fallback_response)
                except Exception as fallback_error:
                    print(f"Fallback also failed: {fallback_error}")
                    raise HTTPException(
                        status_code=500,
                        detail=f"Service temporarily unavailable. Please try again later."
                    )
    
    # If agent not initialized, use fallback
    try:
        fallback_response = get_weather_fallback(request.message)
        return ChatResponse(response=fallback_response)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Service temporarily unavailable. Please check your configuration."
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
