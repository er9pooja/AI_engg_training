"""Concept 3: Giving clear instructions through prompt engineering.

The prompt asks for four specific parts in the response.
Run: python 03_prompt_engineering_feedback_analysis.py
"""
from common import get_client

client, MODEL = get_client()

prompt = """
Analyze this customer feedback.

Give:
1. Overall sentiment
2. Positive points
3. Negative points
4. One recommendation

Feedback:
The product quality is excellent, but delivery was very late.
"""

resp = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": prompt}],
)

print(resp.choices[0].message.content)
print("Total tokens:", resp.usage.total_tokens)
