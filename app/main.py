from fastapi import FastAPI
from app.common.types import MarketSnapshot, AgentDecision, ResearchQuery, QARequest, QAResponse
from app.agents.orchestrator import run_playbook
from app.research.crawler import crawl
from app.rag.qa_chain import answer

app = FastAPI(title="M&A Agent MVP")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/agents/run", response_model=AgentDecision)
def run_agents(snapshot: MarketSnapshot):
    return run_playbook(snapshot)


@app.post("/research/crawl")
def research(q: ResearchQuery):
    return [d.model_dump() for d in crawl(q)]


@app.post("/qa", response_model=QAResponse)
def qa(req: QARequest):
    ans, refs = answer(req.question, top_k=req.top_k)
    return QAResponse(answer=ans, references=refs)
