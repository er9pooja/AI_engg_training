"""Practice 2: a summarizer app. Paste any text, pick a style, get a summary.

Run:  python practice1_summarizer_app.py
"""
from common import get_client

client, MODEL = get_client()

STYLES = {
    "1": "3 short bullet points",
    "2": "one sentence a 10-year-old understands",
    "3": "a tweet under 280 characters with 2 hashtags",
    "4": "an email subject line and a 3-line email body",
}


def read_text():
    print("Paste your text. Press Enter on an empty line when done:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def summarize(text, style):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": f"Summarize the user's text as {style}. Use only facts from the text."},
            {"role": "user", "content": text},
        ],
    )
    return response.choices[0].message.content


while True:
    text = read_text()
    if not text:
        print("No text given. Bye!")
        break
    print("\nStyles:")
    for key, style in STYLES.items():
        print(f"  {key}. {style}")
    choice = input("Pick a style (1-4): ").strip()
    style = STYLES.get(choice, STYLES["1"])
    print(f"\n--- Summary ({style}) ---")
    print(summarize(text, style))
    print(f"--- {len(text.split())} words in -> summary above ---\n")
    if input("Summarize another text? (y/n): ").strip().lower() != "y":
        print("Bye!")
        break
