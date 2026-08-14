from app.llm import generate_support_response


question = question = """
My CAP application is deployed to SAP BTP.
The HDI container deployment fails with a database
artifact conflict. Explain the likely causes and
what I should investigate first.
"""

answer = generate_support_response(question)

print("\n--- Gemini Response ---\n")
print(answer)