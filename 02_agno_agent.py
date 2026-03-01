"""
Call Agno agent
- TavilyTools enable an Agent to search the web using the Tavily API.
- Agent is a class that represents an agent.
- Groq is a class that represents a model.
- TavilyTools is a class that represents a tool.
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools()],
    markdown=True,
    debug_mode=True
)

agent.print_response("What is the weather like today in Porto Alegre?") 
