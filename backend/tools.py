"""
Weather tool for LangChain agent.
Provides mock weather data for demonstration purposes.
"""
from langchain.tools import tool
import random


@tool
def get_weather(city: str) -> str:
    """
    Get the current weather for a given city.
    
    Args:
        city: The name of the city to get weather for
        
    Returns:
        A string describing the current weather conditions
    """
    # Mock weather data for demonstration
    # In production, replace with actual weather API calls
    
    temperatures = [18, 20, 22, 24, 26, 28, 30, 32]
    conditions = ["Sunny", "Partly Cloudy", "Cloudy", "Rainy", "Clear"]
    humidity_levels = [45, 50, 55, 60, 65, 70, 75]
    
    temp = random.choice(temperatures)
    condition = random.choice(conditions)
    humidity = random.choice(humidity_levels)
    
    weather_info = (
        f"Current weather in {city.title()}:\n"
        f"Temperature: {temp}°C\n"
        f"Condition: {condition}\n"
        f"Humidity: {humidity}%"
    )
    
    return weather_info
