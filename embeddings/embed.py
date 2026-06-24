import json

with open(
"data/processed/chunks.json",
"r"
) as file:

    chunks=json.load(
        file
    )

for i,item in enumerate(
chunks
):

    item["embedding"]=[
        i+1,
        i+2,
        i+3
    ]

with open(
"data/processed/embedded_chunks.json",
"w"
) as file:

    json.dump(
        chunks,
        file,
        indent=2
    )

print(
"Local Embeddings Created"
)