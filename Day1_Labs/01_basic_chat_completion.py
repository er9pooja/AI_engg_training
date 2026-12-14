"""Concept 1: Basic chat completion with system and user messages.

Prerequisite: Keep your common.py file in the same folder.
Run: python 01_basic_chat_completion.py
"""
from common import get_client

client, MODEL = get_client()

resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": (
                "You are a Python programming instructor. "
                "Explain concepts with simple examples."
            ),
        },
        {
            "role": "user",
            "content": "Explain Python dictionaries.",
        },
    ],
)

print(resp.choices[0].message.content)

usage = resp.usage
print(f"Input tokens: {usage.prompt_tokens}")
print(f"Output tokens: {usage.completion_tokens}")
