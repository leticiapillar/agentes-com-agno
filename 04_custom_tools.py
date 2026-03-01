"""
Create a custom tool for Agno
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools

from dotenv import load_dotenv
load_dotenv()

def convert_celsius_to_fahrenheit(celsius: float) -> float:
    """
    Convert Celsius to Fahrenheit

    Args:
        celsius: Temperature in Celsius

    Returns:
        Temperature in Fahrenheit
    """
    return (celsius * 9/5) + 32

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        TavilyTools(),
        convert_celsius_to_fahrenheit
    ],
    markdown=True,
)

agent.print_response("What is the weather in Porto Alegre today?")
