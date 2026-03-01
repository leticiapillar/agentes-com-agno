"""
Call Financial Agent
- YFinanceTools enable an Agent to access stock data, financial information and more from Yahoo Finance.
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[YFinanceTools()],
    description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    instructions=["Format your response using markdown and use tables to display data where possible."],
    # markdown=True,
    # debug_mode=True
)

agent.print_response("What is the current price of Apple, Google and Microsoft stock?", markdown=True)

