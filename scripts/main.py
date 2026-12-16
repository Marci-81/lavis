from ollama import chat
from pathlib import Path
from sys import exit

p = Path(__file__).parents[1].resolve() #-> path to the project dir

print(str(p))
exit()

def read_file(path) -> list:
    out = []

    with open(path,"r") as file:
        for lines in file:
            out.append(lines)

    return out

messages = [
    {
        "role": "user",
        "content": "Why is the sky blue?",
    },
]

toolset = {
    "read_file" : read_file
}

response = chat("qwen3-vl:8b", messages=messages)
print(response["message"]["content"])

# Keep conversation context and add the new user message
messages.append(response["message"])
messages.append({"role": "user", "content": "Say: Have a nice day!"})

response2 = chat("qwen3-vl:8b", messages=messages, think=False)
print(response2["message"]["content"])