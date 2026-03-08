from agno.agent import Agent, RunOutput
from agno.models.google import Gemini
from agno.tools.hackernews import HackerNewsTools
from agno.utils.pprint import pprint_run_response

from fastapi import FastAPI
import uvicorn

from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    tools=[HackerNewsTools()],
    instructions="Write a report on the topic. Output only the report.",
    markdown=True,
)
# agent.print_response("Trending startups and products.", stream=True)

# Run agent and return the response as a variable
# response: RunOutput = agent.run("Trending startups and products.")

# # Print the response in markdown format
# pprint_run_response(response, markdown=True)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API HackerNews Agent"}

@app.post("/news")
def news(question: str):
    response: RunOutput = agent.run(question)
    return {"message": response.content}

if __name__ == "__main__":
    uvicorn.run("hackernews_agent:app", host="0.0.0.0", port=8000, reload=True)
