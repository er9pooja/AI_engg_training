"""Practice 3: a quiz maker. The model writes a quiz as JSON (structured output),
Pydantic checks it, then you answer the questions and get a score.

Run:  python practice1_quiz_maker.py
"""
from pydantic import BaseModel, Field, ValidationError

from common import get_client

client, MODEL = get_client()


class Question(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    answer: int = Field(ge=1, le=4, description="number of the correct option, 1-4")
    explanation: str


class Quiz(BaseModel):
    topic: str
    questions: list[Question] = Field(min_length=1)


def make_quiz(topic, count):
    system = ('Write a multiple-choice quiz. Reply ONLY with JSON: {"topic": str, "questions": '
              '[{"question": str, "options": [4 strings], "answer": 1-4, "explanation": str}]}')
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": f"{count} beginner questions about: {topic}"}]
    for _ in range(3):                                    # retry if the JSON is invalid
        raw = client.chat.completions.create(model=MODEL, messages=messages,
                                             response_format={"type": "json_object"}).choices[0].message.content
        try:
            return Quiz.model_validate_json(raw)
        except ValidationError as e:
            messages += [{"role": "assistant", "content": raw},
                         {"role": "user", "content": f"Fix the JSON. Errors: {e.errors(include_url=False)}"}]
    raise RuntimeError("could not get a valid quiz")


topic = input("Quiz topic (e.g. Python lists, RAG, Azure VMs): ").strip() or "Python basics"
count = input("How many questions? (1-5): ").strip()
count = int(count) if count.isdigit() and 1 <= int(count) <= 5 else 3

quiz = make_quiz(topic, count)
score = 0
for n, q in enumerate(quiz.questions, start=1):
    print(f"\nQ{n}. {q.question}")
    for i, option in enumerate(q.options, start=1):
        print(f"   {i}. {option}")
    picked = input("Your answer (1-4): ").strip()
    if picked == str(q.answer):
        score += 1
        print("   Correct!")
    else:
        print(f"   Not quite. Answer: {q.answer}. {q.options[q.answer - 1]}")
    print(f"   Why: {q.explanation}")

print(f"\nScore: {score}/{len(quiz.questions)}")
