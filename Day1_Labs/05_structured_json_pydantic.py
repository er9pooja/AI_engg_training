"""Concept 5: Structured JSON output and Pydantic validation.

The model is asked to return JSON. json.loads converts that JSON text
into a Python dictionary, and Pydantic checks its fields and types.

Prerequisites:
    pip install pydantic
    Keep common.py in the same folder.

Run: python 05_structured_json_pydantic.py
"""
import json
from typing import Literal

from pydantic import BaseModel, ValidationError

from common import get_client


client, MODEL = get_client()


class SupportTicket(BaseModel):
    customer_name: str
    issue: str
    priority: Literal["Low", "Medium", "High"]
    category: Literal["Hardware", "Software", "Network"]
    recommended_action: str


complaint = """
My name is Rahul.
My laptop is not starting.
This is urgent because I have an important client meeting.
"""

try:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
You are an IT support ticket classifier.

Extract:
1. Customer name
2. Issue
3. Priority: Low, Medium or High
4. Category: Hardware, Software or Network
5. Recommended action

Return ONLY a valid JSON object with these exact field names:
customer_name, issue, priority, category, recommended_action.
Do not add Markdown code fences.
""",
            },
            {"role": "user", "content": complaint},
        ],
        response_format={"type": "json_object"},
    )

    output = resp.choices[0].message.content

    print("\n===== RAW LLM RESPONSE =====")
    print(output)

    # Step 1: Convert JSON text into a Python dictionary.
    data = json.loads(output)

    # Step 2: Validate the dictionary using the Pydantic model.
    result = SupportTicket(**data)

    print("\n===== VALIDATED SUPPORT TICKET =====")
    print(result.model_dump_json(indent=4))

    print("\nTotal tokens:", resp.usage.total_tokens)

except json.JSONDecodeError as error:
    print("\nInvalid JSON returned by the model:")
    print(error)

except ValidationError as error:
    print("\nPydantic validation error:")
    print(error)

except Exception as error:
    print("\nApplication error:")
    print(error)
