"""Concept 2: Zero-shot prompting.

The model classifies feedback without being given examples.
Run: python 02_zero_shot_classification.py
"""
from common import get_client

client, MODEL = get_client()

prompt = """
Classify the following feedback into:
Positive, Negative or Neutral.

Feedback:
The product quality is excellent, but delivery was very late.

Return only the category.
"""

resp = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": prompt}],
)

print("Classification:", resp.choices[0].message.content)
print("Total tokens:", resp.usage.total_tokens)
