"""
Use SQLite as the database for an Agent.
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools
from agno.db.sqlite import SqliteDb

from dotenv import load_dotenv
load_dotenv()


db = SqliteDb(db_file="db/data.db")

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools()],
    db=db,
    add_history_to_context=True,
    add_datetime_to_context=True,
    num_history_runs=5,
    markdown=True,
)

# The Agent sessions and runs will now be stored in SQLite
agent.print_response("How many people live in Canada?")
agent.print_response("What is their national anthem?")
agent.print_response("List my messages one by one")
