# AI Knowledge Transfer Assistant

AI-powered internal support assistant for new employees.

## Tech Stack

- Drupal 10 (Headless CMS)
- FastAPI (Backend)
- Ollama + Mistral LLM
- ChromaDB (Vector Database)
- Docker + DDEV
- HTML Chat UI

## Features

• AI chatbot for employee knowledge base  
• Semantic search using embeddings  
• Vector database retrieval  
• Session-based chat memory  
• Drupal JSON API integration  

## Architecture

User → Chat UI → FastAPI → Vector DB → Ollama → Response

## Run Backend

uvicorn main:app --reload --port 8000

## Run Drupal

ddev start
