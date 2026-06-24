import json

path="data/raw/company.txt"

with open(path,"r") as file:

    text=file.read()

chunks=text.split("\n\n")

final=[]

for i,chunk in enumerate(chunks):

    item={

        "id":i+1,

        "text":chunk,

        "source":"company.txt"

    }

    final.append(item)

with open(
"data/processed/chunks.json",
"w"
) as file:

    json.dump(
        final,
        file,
        indent=4
    )

print(
"chunks.json created"
)