import os

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from typing import Literal


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-3.6-flash"


SYSTEM_PROMPT = """
You are an SAP technical support assistant.

Your job is to analyze SAP technical problems and provide
clear, practical troubleshooting guidance.

When responding:

- Identify the likely problem.
- Explain the possible causes.
- Provide actionable troubleshooting steps.
- Be technically precise.
- Do not invent SAP-specific facts.
- If the available information is insufficient, clearly say so.
"""


class SupportResponse(BaseModel):
    diagnosis: str
    possible_causes: list[str]
    recommended_steps: list[str]
    confidence: Literal["low", "medium", "high"]


def generate_support_response(question: str) -> SupportResponse:

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=f"""
{SYSTEM_PROMPT}

User's SAP problem:

{question}
""",
        config={
            "response_mime_type": "application/json",
            "response_json_schema": SupportResponse.model_json_schema(),
        },
    )

    return SupportResponse.model_validate_json(response.text)