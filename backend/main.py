import json, re
from pathlib import Path
import chromadb
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "knowledge/content.json").read_text(encoding="utf-8"))
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
store = chromadb.EphemeralClient().create_collection("portfolio", metadata={"hnsw:space": "cosine"})

docs, metas = [], []
for s in DATA["sections"]:
    for i in s["items"]:
        head = f'{i["title"]} ({i["kind"]})' if "kind" in i else i["title"]
        def add(label, body):
            docs.append(f"{head}. {label}: {body}")
            metas.append({"key": i.get("key", ""), "source": s["title"]})
        add(s["title"], i["text"])
        if "key" in i:
            add("Problem solved", i["problem"])
            add("Technologies used", i["tech"])
            add("Her individual contribution", i["mine"] or "not specified in the verified information")
store.add(ids=[str(n) for n in range(len(docs))], documents=docs,
          embeddings=model.encode(docs).tolist(), metadatas=metas)

NAMES = {"email": "email", "aware": "aware", "cloud": "cloud|rainfall", "workforcex": "work ?force", "powerbi": "power ?bi|dashboard"}
UNKNOWN = "I don't have verified information about that. Try asking about her skills, projects, internship, research or education."
app = FastAPI()

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=300)

@app.get("/api/content")
def content():
    return DATA

# Swap this function's final line for an LLM call later; retrieval stays the same.
@app.post("/api/chat")
def chat(q: Question):
    named = [k for k, p in NAMES.items() if re.search(p, q.question, re.I)]
    where = {"key": named[0]} if len(named) == 1 else None
    r = store.query(query_embeddings=model.encode([q.question]).tolist(), n_results=2, where=where)
    hits = [(d, m, 1 - x) for d, m, x in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])]
    best = hits[0][2]
    if best < (0.2 if named else 0.35):
        return {"answer": UNKNOWN, "sources": []}
    keep = [h for h in hits if h[2] >= best - 0.06]
    return {"answer": "\n\n".join(h[0] for h in keep), "sources": sorted({h[1]["source"] for h in keep})}

app.mount("/", StaticFiles(directory=ROOT / "frontend", html=True))
