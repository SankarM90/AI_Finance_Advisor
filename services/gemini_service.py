import os
import requests


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)


def get_financial_advice(income, expenses, savings):

    if not GEMINI_API_KEY:
        return "Gemini API key is missing."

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

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent"
    )

    try:
        response = requests.post(
            url,
            headers={
                "x-goog-api-key": GEMINI_API_KEY,
                "Content-Type": "application/json"
            },
            json={
                "contents": [
                    {
                        "parts": [
                            {"text": prompt}
                        ]
                    }
                ]
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["candidates"][0]["content"]["parts"][0]["text"]

    except requests.exceptions.RequestException as error:
        return f"Gemini API connection error: {error}"

    except (KeyError, IndexError, TypeError):
        return "Unable to read Gemini AI response."