import os
import requests

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:1b"
)


def get_financial_advice(income, expenses, savings):

    prompt = f"""
    You are a helpful personal finance advisor.

    Monthly Income: Rs. {income}
    Monthly Expenses: Rs. {expenses}
    Monthly Savings: Rs. {savings}

    Please provide:
    1. Financial health analysis
    2. Budget improvement suggestions
    3. Savings recommendations
    4. Ways to reduce unnecessary expenses

    Keep the advice simple and practical.
    Do not recommend specific investments.
    """

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        return response.json().get(
            "response",
            "No advice generated."
        )

    except requests.exceptions.RequestException as error:
        return f"Ollama connection error: {error}"