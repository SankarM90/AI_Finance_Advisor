import os
import requests

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "https://ollama.com"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "gemma4:31b"
)

OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")


def get_financial_advice(income, expenses, savings):

    if not OLLAMA_API_KEY:
        return "Ollama Cloud API key is missing."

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
            f"{OLLAMA_URL}/api/chat",
            headers={
                "Authorization": f"Bearer {OLLAMA_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result.get(
            "message", {}
        ).get(
            "content",
            "No advice generated."
        )

    except requests.exceptions.RequestException as error:
        return f"Ollama Cloud connection error: {error}"