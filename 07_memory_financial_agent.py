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
    db=SqliteDb(db_file="db/financial_agent_memory.db"),
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=5,
    markdown=True,
    description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    instructions=["You are a financial analyst and have different clients. Each client has a different preference. Remember their preferences and use them to provide personalized responses."],
    # markdown=True,
    # debug_mode=True
)

# agent.print_response("I'm an investor from Brazil and I'm interested in tech stocks. Give me stock by a table", 
#     session_id="tech_sessions_1",
#     user_id="tech_investor",
#     markdown=True)
# agent.print_response("I'm an investor from Braszil and I prefer to invest in stocks with dividends. Give me stock by a text", 
#     session_id="dividend_sessions_1",
#     user_id="dividend_investor",
#     markdown=True)

agent.print_response("What is the current price of Amazon and Google?", 
    session_id="tech_sessions_2",
    user_id="tech_investor",
    markdown=True)

agent.print_response("What is the current price of Itau and Bradesco?", 
    session_id="dividend_sessions_2",
    user_id="dividend_investor",
    markdown=True)
