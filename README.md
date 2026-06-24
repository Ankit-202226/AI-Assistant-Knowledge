# AI Knowledge Assistant

## Overview

AI Knowledge Assistant is a local Retrieval-Augmented Generation (RAG) application designed to help users search internal knowledge and receive contextual answers.

The system processes documents, retrieves relevant information, generates answers using a local Large Language Model, and provides citations with response metadata.

This project was built as part of onboarding to understand how modern AI systems connect ingestion, retrieval, generation, APIs, and user interfaces.

---

## Problem Statement

New engineers often spend time searching across documents and scattered information.

This assistant centralizes knowledge and enables users to ask natural language questions and receive contextual answers.

---

## Objectives

* Build a local AI assistant
* Understand Retrieval-Augmented Generation
* Process and retrieve documents
* Connect backend and frontend systems
* Generate contextual answers
* Track system performance


## Features

### AI Question Answering

Users can ask questions in natural language.

### Citation Support

Displays source information used for answer generation.

### Confidence Score

Shows confidence estimation for generated responses.

### Query History

Stores recent user questions.

### Logging

Tracks request latency and queries.

### Export Support

Allows generated content to be exported.

### Dashboard

Displays usage metrics.

## Architecture

Documents
    ↓
Ingestion
    ↓
Chunking
    ↓
Embeddings
    ↓
Retrieval
    ↓
LLM (Ollama)
    ↓
FastAPI
    ↓
Next.js UI

## Tech Stack

### Frontend

* Next.js
* React
* Tailwind CSS

### Backend

* FastAPI
* Python

### AI Layer

* Ollama
* LLM

### Data Layer

* JSON
* Chunk Storage

---

## Folder Structure

```plaintext
AI-Knowledge-Assistant

api/
server.py

data/
raw/
processed/

embeddings/

rag/

ui/

logs/

exports/

README.md
```

---

## Setup

### Backend

```bash
pip install -r requirements.txt
uvicorn api.server:app --reload
```

Backend URL:

plaintext
http://127.0.0.1:8000


### Frontend

```bash
cd ui
npm install
npm run dev
```

Frontend URL:

```plaintext
http://localhost:3000
```

---

## Example Questions

* What is FloCard?
* Explain onboarding
* Explain release process
* What is RAG?

---

## Sample Workflow

User Question
     ↓
Retrieve Context
     ↓
Generate Response
     ↓
Display Answer
     ↓
Show Citation
     ↓
Store Logs

## Key Learnings

* Retrieval-Augmented Generation
* Embeddings
* Context Retrieval
* FastAPI APIs
* Frontend Integration
* AI System Design
* Logging and Evaluation

---

## Future Improvements

* Vector Database
* Better Retrieval Ranking
* Authentication
* Cloud Deployment
* Monitoring Dashboard
* User Feedback Analytics

---

## Author

Created as part of onboarding and learning modern AI application architecture.
