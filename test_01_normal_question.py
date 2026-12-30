
from rag_setup import ask_rag

question = "How can I track my order?"

response = ask_rag(question)

print("TEST 01: NORMAL QUESTION")
print("Question:", question)
print("AI Response:", response)
