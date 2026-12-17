from ollama import chat

from config import MODEL
from tools import toolset
from config import p

GRAY, RESET = "\033[90m", "\033[0m"

system_prompt = (p / "scripts" / "ARCHITECTURE.md").read_text(encoding="utf-8")
messages = [{"role": "assistant", "content": system_prompt}]

print(f"lavis chat ({MODEL}) - type 'exit' or press Ctrl+D to quit.\n")

#chat begin
while True:
    try:
        user_input = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
        break
    if not user_input:
        continue
    if user_input.lower() in ("exit", "quit"):
        print("Bye!")
        break
 
    messages.append({"role": "user", "content": user_input})
    print("\nlavis: ", end="", flush=True)
 
    answer = ""
    in_thinking = False
    for chunk in chat(MODEL, messages=messages, stream=True, options={"num_ctx": 8192}):        
        msg = chunk.message
        if msg.thinking:  # the model's reasoning, shown in gray
            if not in_thinking:
                print(GRAY, end="")
                in_thinking = True
            print(msg.thinking, end="", flush=True)
        if msg.content:  # the real answer
            if in_thinking:
                print(RESET + "\n", end="")
                in_thinking = False
            print(msg.content, end="", flush=True)
            answer += msg.content
    print(RESET + "\n")
 
    messages.append({"role": "assistant", "content": answer})