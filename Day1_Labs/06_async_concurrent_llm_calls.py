"""Concept 6: Asynchronous LLM calls using asyncio.gather().

This example sends three questions concurrently rather than waiting for
each LLM response before sending the next one.

Prerequisites:
    pip install openai python-dotenv

Expected .env variables:
    AZURE_AI_ENDPOINT=your_endpoint
    AZURE_AI_API_KEY=your_api_key
    AZURE_AI_DEPLOYMENT=your_deployment_name

Run:
    python 06_async_concurrent_llm_calls.py
"""
import os
import asyncio

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

ENDPOINT = os.getenv("AZURE_AI_ENDPOINT")
API_KEY = os.getenv("AZURE_AI_API_KEY")
MODEL = os.getenv("AZURE_AI_DEPLOYMENT")

client = AsyncOpenAI(
    base_url=ENDPOINT,
    api_key=API_KEY,
)


async def ask_ai(question):
    print("\nSending:", question)

    response = await client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a Python programming instructor. "
                    "Explain concepts with simple examples."
                ),
            },
            {"role": "user", "content": question},
        ],
    )

    answer = response.choices[0].message.content

    print("\nCompleted:", question)
    print("Input tokens:", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)

    return answer


async def main():
    questions = [
        "Explain Python functions.",
        "Explain Python classes.",
        "Explain Python decorators.",
    ]

    # Create coroutine tasks for all questions.
    tasks = [ask_ai(question) for question in questions]

    # Run the calls concurrently and collect results.
    results = await asyncio.gather(*tasks)

    print("\n========== FINAL RESULTS ==========")

    for question, answer in zip(questions, results):
        print("\nQuestion:", question)
        print("Answer:", answer)

    await client.close()


if __name__ == "__main__":
    asyncio.run(main())
