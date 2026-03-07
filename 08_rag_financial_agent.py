"""
Call Financial Agent
- YFinanceTools enable an Agent to access stock data, financial information and more from Yahoo Finance.
"""

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.db.sqlite import SqliteDb

from agno.vectordb.chroma import ChromaDb
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.chunking.semantic import SemanticChunking
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.models.google import Gemini

from dotenv import load_dotenv
load_dotenv()

db = SqliteDb(db_file="db/financial_agent_br.db")

vector_db = ChromaDb(
    collection="financial_agent_br",
    path="db/chromadb",
    persistent_client=True,
    embedder=GeminiEmbedder(id="gemini-embedding-001"),
)

knowledge = Knowledge(
    vector_db=vector_db,
)

knowledge.insert(
    path="files/itau/",
    skip_if_exists=True
)

knowledge.insert(
    path="files/bradesco/",
    skip_if_exists=True
)

agent = Agent(
    model=Gemini(id="gemini-3-flash-preview"),
    tools=[YFinanceTools()],
    db=db,
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=5,
    knowledge=knowledge,
    add_knowledge_to_context=True,
    markdown=True,
    description="Você é um analista de investimentos que pesquisa preços de ações, recomendações de analistas e fundamentos de ações.",
    instructions=["Você é um analista financeiro e tem diferentes clientes. Cada cliente tem uma preferência diferente. Lembre-se das preferências de cada cliente e use-as para fornecer respostas personalizadas."],
    # markdown=True,
    # debug_mode=True
)

# agent.print_response("Eu sou um investidor do Brasil e estou interessado em ações do setor financeiro. Dê-me as informações em formato de tabela", 
#     session_id="financial_sessions_1",
#     user_id="financial_investor",
#     markdown=True)
# agent.print_response("Eu sou um investidor do Brasil e prefiro investir em ações com dividendos. Dê-me ações em formato de texto", 
#     session_id="dividend_sessions_1",
#     user_id="dividend_investor",
#     markdown=True)

agent.print_response("Qual é o custo de crédito do Itaú em 4T25?", 
    session_id="financial_sessions_1",
    user_id="financial_investor",
    markdown=True)

agent.print_response("Qual o percentual de funcionário mulheres em 4T25 no Bradesco?", 
    session_id="dividend_sessions_1",
    user_id="dividend_investor",
    markdown=True)
