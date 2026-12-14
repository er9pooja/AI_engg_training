"""Practice 1: a simple chatbot that remembers the conversation.

Commands:  reset = forget the conversation   quit = leave
Run:  python practice1_chatbot.py
"""
from common import get_client

client, MODEL = get_client()

SYSTEM = "You are a friendly study buddy for an AI engineering course. Keep answers under 80 words."
history = [{"role": "system", "content": SYSTEM}]
total_tokens = 0

print("Chatbot ready. Type 'reset' to start over, 'quit' to leave.\n")
while True:
    try:
        user = input("You: ").strip()
    except EOFError:                      # input ended (for example a piped file)
        break
    if not user:
        continue
    if user.lower() in ("quit", "exit"):
        break
    if user.lower() == "reset":
        history = history[:1]             # keep only the system message
        print("(conversation cleared)\n")
        continue

    history.append({"role": "user", "content": user})
    response = client.chat.completions.create(model=MODEL, messages=history)
    answer = response.choices[0].message.content
    history.append({"role": "assistant", "content": answer})   # the memory: send everything next time

    total_tokens += response.usage.total_tokens
    print(f"Bot: {answer}")
    print(f"     ({len(history) - 1} messages in memory, {total_tokens} tokens used so far)\n")

print("Bye!")
