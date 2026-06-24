import json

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

best=None

for item in chunks:

    if (
        question.lower()
        in
        item[
        "text"
        ].lower()
    ):

        best=item

        break

if best:

    print()

    print(
        "Found:"
    )

    print()

    print(
        best[
        "text"
        ]
    )

else:

    print()

    print(
        chunks[0][
        "text"
        ]
    )