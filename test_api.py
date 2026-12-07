
from chatbot import get_response

question = "What is Artificial Intelligence? Explain in simple words."

print("\nConnecting to Gemini...\n")

answer = get_response(question)

if answer:
    print("Gemini Response:")
    print(answer)
else:
    print("No response received.")
