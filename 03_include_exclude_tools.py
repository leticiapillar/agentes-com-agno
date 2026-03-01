from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.calculator import CalculatorTools
from agno.tools.yfinance import YFinanceTools

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        CalculatorTools(
            exclude_tools=["exponentiate", "factorial", "is_prime", "square_root"],
        ),
        YFinanceTools(include_tools=["get_current_stock_price"]),
    ],
    markdown=True,
)

agent.print_response(
    "Get the stock price of AAPL and NVDA, then calculate the sum of both prices.",
)