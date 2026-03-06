from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker
import requests
import ollama
import chromadb
from chromadb.config import Settings
import uuid

# -----------------------------
# FASTAPI
# -----------------------------

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# DATABASE
# -----------------------------

engine = create_engine("sqlite:///chat_history.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String)
    role = Column(String)
    message = Column(Text)

Base.metadata.create_all(bind=engine)

# -----------------------------
# DRUPAL API
# -----------------------------

DRUPAL_API = "http://127.0.0.1:54983/jsonapi/node/faq"

# -----------------------------
# CHROMADB
# -----------------------------

client = chromadb.Client(Settings(persist_directory="./chroma_db"))
collection = client.get_or_create_collection("faq_collection")

# -----------------------------
# REQUEST MODEL
# -----------------------------

class ChatRequest(BaseModel):
    question: str
    session_id: str | None = None

# -----------------------------
# FETCH FAQ
# -----------------------------

def fetch_faqs():
    response = requests.get(DRUPAL_API, verify=False)
    data = response.json()

    faqs = []
    ids = []

    for item in data["data"]:
        nid = str(item["attributes"]["drupal_internal__nid"])
        title = item["attributes"]["title"]
        body = item["attributes"]["body"]["value"]

        content = f"{title}\n{body}"

        ids.append(nid)
        faqs.append(content)

    return ids, faqs

# -----------------------------
# REINDEX
# -----------------------------

@app.post("/reindex")
def reindex():

    global collection

    ids, faqs = fetch_faqs()

    try:
        client.delete_collection("faq_collection")
    except:
        pass

    collection = client.get_or_create_collection("faq_collection")

    for i in range(len(faqs)):
        embedding = ollama.embeddings(
            model="nomic-embed-text",
            prompt=faqs[i]
        )["embedding"]

        collection.add(
            ids=[ids[i]],
            embeddings=[embedding],
            documents=[faqs[i]]
        )

    return {"status": "Reindex completed successfully"}

# -----------------------------
# CHAT ENDPOINT (POST)
# -----------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    session_id = request.session_id or str(uuid.uuid4())
    question = request.question

    db = SessionLocal()

    # Save user message
    db.add(ChatHistory(session_id=session_id, role="user", message=question))
    db.commit()

    # Create embedding
    query_embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=question
    )["embedding"]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    context = "\n\n".join(results["documents"][0])

    system_prompt = f"""
You are a professional support assistant.

STRICT RULES:
- Answer ONLY using FAQ content.
- If answer not found say: "Information not available in our knowledge base."
- Be concise.

FAQ Content:
{context}
"""

    # Load history
    history = db.query(ChatHistory).filter(
        ChatHistory.session_id == session_id
    ).all()

    messages = [{"role": "system", "content": system_prompt}]

    for msg in history:
        messages.append({"role": msg.role, "content": msg.message})

    response = ollama.chat(
        model="mistral",
        messages=messages
    )

    answer = response["message"]["content"]

    # Save assistant message
    db.add(ChatHistory(session_id=session_id, role="assistant", message=answer))
    db.commit()
    db.close()

    return {
        "session_id": session_id,
        "answer": answer
    }
