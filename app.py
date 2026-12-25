from flask import Flask, render_template, request

from config import Config
from services.finance_service import calculate_finances
from services.ollama_service import get_financial_advice

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    try:
        income = float(request.form.get("income", 0))

        expenses = {
            "rent": float(request.form.get("rent", 0)),
            "food": float(request.form.get("food", 0)),
            "transport": float(request.form.get("transport", 0)),
            "shopping": float(request.form.get("shopping", 0))
        }

        if income < 0 or any(value < 0 for value in expenses.values()):
            raise ValueError("Amounts cannot be negative")

        financial_data = calculate_finances(
            income,
            expenses
        )

        advice = get_financial_advice(
            financial_data["income"],
            financial_data["total_expenses"],
            financial_data["savings"]
        )

        return render_template(
            "result.html",
            financial_data=financial_data,
            ai_advice=advice
        )

    except (ValueError, TypeError):
        return render_template(
            "index.html",
            error="Please enter valid financial details."
        ), 400


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])