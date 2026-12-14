from services.llm_service import generate_answer

question = "What is artificial intelligence?"

context = """
Artificial intelligence is a branch of computer science
that focuses on creating machines capable of performing
tasks that normally require human intelligence.
"""

answer = generate_answer(question, context)

print("Question:", question)
print("\nAI Answer:", answer)