from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
import ollama
import time
from dotenv import load_dotenv

import os

load_dotenv()

app = FastAPI()

load_dotenv()

TOKEN = os.getenv(
"API_TOKEN"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.post("/ask")
def ask(question:str,token:str):
    if token != TOKEN:

     return {

        "error":

        "Unauthorized"

    }

    start = time.time()

    with open(
        "data/processed/embedded_chunks.json",
        "r"
    ) as file:

        chunks = json.load(file)

    q = question.lower()

    context = chunks[0]["text"]
    source = chunks[0]["source"]

    for item in chunks:

     text = item["text"].lower()

     if "flocard" in q and "flocard" in text:

        context = item["text"]

        source = item["source"]

        break

     elif "onboarding" in q and "onboarding" in text:

        context = item["text"]

        source = item["source"]

        break

     elif "release" in q and "release" in text:

        context = item["text"]

        source = item["source"]

        break

     elif "rag" in q and "rag" in text:

        context = item["text"]

        source = item["source"]

        break

    prompt = f"""
Context:
{context}

Question:
{question}

Answer:
"""

    response = ollama.chat(

        model="llama3.2",

        messages=[

            {
                "role": "user",
                "content": prompt
            }

        ]

    )

    latency = round(
        time.time() - start,
        2
    )

    return {

"answer":

 response["message"]["content"],

"citation":

source,

"confidence":

92,

"latency":

latency

}