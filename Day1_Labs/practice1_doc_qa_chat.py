"""Practice 4: chat with the company documents (the Module 6 RAG chain in a loop).

Try:  How fast must I report a security incident?
      What is the hotel limit in Tokyo?
      What should I do for ERR-5003?
      Who won the cricket world cup?      (not in the documents)
Run:  python practice1_doc_qa_chat.py
"""
from rag_tool import rag_answer

print("Ask about the security policy, travel policy or incident runbook. Type 'quit' to leave.\n")
while True:
    try:
        question = input("Question: ").strip()
    except EOFError:
        break
    if not question:
        continue
    if question.lower() in ("quit", "exit"):
        break
    result = rag_answer(question)
    print(f"Answer : {result['answer']}")
    print(f"Sources: {', '.join(result['sources']) or 'none'}\n")
print("Bye!")
