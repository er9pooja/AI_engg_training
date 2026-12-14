"""Concept 4: Few-shot prompting.

The prompt includes examples so the model can learn the expected
classification pattern before handling a new ticket.
Run: python 04_few_shot_classification.py
"""
from common import get_client

client, MODEL = get_client()

resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": "Classify IT tickets as Network, Hardware or Software.",
        },
        {"role": "user", "content": "Wi-Fi is not connecting."},
        {"role": "assistant", "content": "Network"},
        {"role": "user", "content": "My laptop screen is broken."},
        {"role": "assistant", "content": "Hardware"},
        {"role": "user", "content": "Python application is crashing."},
        {"role": "assistant", "content": "Software"},
        {"role": "user", "content": "VPN connection is failing."},
    ],
)

print("Classification:", resp.choices[0].message.content)
print("Total tokens:", resp.usage.total_tokens)
