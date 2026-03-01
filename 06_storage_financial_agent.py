"""
Call Financial Agent
- YFinanceTools enable an Agent to access stock data, financial information and more from Yahoo Finance.
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.db.sqlite import SqliteDb

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[YFinanceTools(include_tools=["get_current_stock_price"])],
    db=SqliteDb(db_file="db/financial_agent.db"),
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=5,
    markdown=True,
    description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    instructions=["Format your response using markdown and use tables to display data where possible."],
    # markdown=True,
    # debug_mode=True
)

agent.print_response("What is the current price of Apple?", 
    session_id="apple_sessions",
    user_id="apple_analyst",
    markdown=True)
agent.print_response("What is the current price of Google?", 
    session_id="google_sessions",
    user_id="google_analyst",
    markdown=True)
agent.print_response("What tickers did we search?", 
    session_id="apple_sessions",
    user_id="apple_analyst",
    markdown=True)
