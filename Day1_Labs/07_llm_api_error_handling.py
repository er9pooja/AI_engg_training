"""Concept 7: Handling common errors from an LLM API call.

This example uses the synchronous client from your existing common.py.

Prerequisites:
    pip install openai

Keep common.py in the same folder.
Run:
    python 07_llm_api_error_handling.py
"""
from common import get_client

from openai import (
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError,
    BadRequestError,
)

client, MODEL = get_client()


def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt},
            ],
        )

        return response.choices[0].message.content

    except AuthenticationError:
        return "Authentication failed. Check API credentials."

    except RateLimitError:
        return "Rate limit reached. Try again later."

    except APIConnectionError:
        return "Connection problem. Check network and endpoint."

    except BadRequestError:
        return "Invalid request. Check model and input parameters."

    except APIStatusError as error:
        return f"API error. Status code: {error.status_code}"

    except Exception as error:
        return f"Unexpected error: {error}"


if __name__ == "__main__":
    answer = ask_ai("Explain RAG in simple terms.")
    print(answer)
