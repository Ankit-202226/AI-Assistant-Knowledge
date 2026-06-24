import json
import ollama

question=input(
"Ask Question: "
)

with open(
"data/processed/embedded_chunks.json",
"r"
) as file:

    chunks=json.load(
        file
    )

context=chunks[0][
"text"
]

prompt=f"""
You are AI Knowledge Assistant.

Use ONLY this context.

Context:
{context}

Question:
{question}

Answer:
"""

response=ollama.chat(

model="llama3.2",

messages=[

{
"role":"user",

"content":prompt

}

]

)

print()

print(
"AI Answer:"
)

print()

print(
response[
"message"
][
"content"
]
)

print()

print(
"Citation:"
)

print(
chunks[0][
"source"
]
)