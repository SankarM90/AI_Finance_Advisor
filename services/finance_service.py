def calculate_finances(income, expenses):
    total_expenses = sum(expenses.values())
    savings = income - total_expenses

    if income > 0:
        savings_percentage = (savings / income) * 100
    else:
        savings_percentage = 0

    return {
        "income": income,
        "total_expenses": total_expenses,
        "savings": savings,
        "savings_percentage": round(savings_percentage, 2)
    }