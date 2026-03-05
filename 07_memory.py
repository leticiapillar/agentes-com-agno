from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.groq import Groq
from agno.tools.tavily import TavilyTools

from dotenv import load_dotenv
load_dotenv()

# Setup your database
db = SqliteDb(db_file="agno.db")

# Setup your Agent with Automatic User Memory
agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools()],
    db=db,
    update_memory_on_run=True, # Automatic memory management
)

# Memories are automatically created from this conversation
agent.print_response("My name is Leticia and I live in Brazil.")

# And automatically recalled here
agent.print_response("Where do I live?")