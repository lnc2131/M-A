# M&A Agent MVP

Minimal, runnable demonstration of:
- Multi-agent trading framework (fundamental, technical, trading, risk)
- LangChain-style research crawler with tool routing (Perplexity/Serper adapters, mocked by default)
- Modular RAG pipeline (preprocess → ingest → hybrid retrieval → QA)
- Online Real-Time Retrieval + Private KB Q&A via FastAPI

## Quickstart

1) Python
- Create venv and install deps:
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

2) Milvus (optional; default uses mock store)
```
docker compose up -d
```
This exposes Milvus on localhost:19530. If unavailable, code falls back to an in-memory mock store.

3) Run API
```
uvicorn app.main:app --reload
```
- Health: GET /health
- Agents: POST /agents/run
- Research: POST /research/crawl
- QA: POST /qa

### Examples
Agents
```
curl -X POST localhost:8000/agents/run -H 'Content-Type: application/json' \
  -d '{"symbol":"AAPL","price":180,"pe_ratio":24,"sentiment":"bullish","volatility":0.02}'
```
Research
```
curl -X POST localhost:8000/research/crawl -H 'Content-Type: application/json' \
  -d '{"query":"NVDA earnings risk analysis","tags":["earnings","risk"]}'
```
QA
```
curl -X POST localhost:8000/qa -H 'Content-Type: application/json' \
  -d '{"question":"What are key risks for NVDA?","top_k":3}'
```

4) CLI demos
```
python scripts/run_agents.py
python scripts/crawl_research.py
python scripts/rag_preprocess.py sample.txt chunks.jsonl
python scripts/rag_ingest.py chunks.jsonl
python scripts/qa_realtime.py "What are key risks for NVDA?"
```

## Architecture
- Orchestrator calls fundamental/technical agents → trading decision → risk cap
- Research router selects provider(s) based on heuristic; providers mocked if no keys
- RAG: preprocess text → ingest to vector store → hybrid retrieval (web + vector) → mock QA

## Keys and Mocks
No keys required to run. Set PERPLEXITY_API_KEY, SERPER_API_KEY, or OPENAI_API_KEY to enable real calls (adapters present but mocked by default).

## Interview Talking Points
- Clear separation of concerns: agents, research adapters, RAG modules
- Provider abstraction enables easy swap between mocks and real APIs
- Hybrid retrieval demonstrates combining live search with private KB
- Dockerized Milvus shows familiarity with vector DB infra; mock fallback ensures portability
