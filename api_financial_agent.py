from fastapi import FastAPI
import uvicorn

from agno.agent import Agent, RunOutput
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

agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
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

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API Financial Agent"}

@app.post("/financial")
def financial(question: str):
    response: RunOutput = agent.run(question)
    return {"message": response.content}

if __name__ == "__main__":
    uvicorn.run("api_financial_agent:app", host="0.0.0.0", port=8000, reload=True)
