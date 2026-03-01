"""
Create a custom tool for Agno
"""

from agno.agent import Agent
from agno.models.google import Gemini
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
    model=Gemini(id="gemini-2.5-flash"),
    tools=[
        TavilyTools(),
        convert_celsius_to_fahrenheit
    ],
    description="Você é um assistente que responde perguntas sobre o tempo.",
    instructions=["Sempre responda em portugues e a temperatura em Fahrenheit."],
    markdown=True,
)

agent.print_response("Qual a temperatura de Porto Alegre hoje?")
