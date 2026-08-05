"""
Turns raw transaction rows into the numbers the dashboard actually
shows: totals, balance, and a category breakdown. Kept separate from
storage.py so the math can be tested and reasoned about independently
of the database.
"""


def calculate_summary(transactions):
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "balance": round(balance, 2),
    }


def category_breakdown(transactions, txn_type="expense"):
    """
    Returns a list of {category, total, pct} dicts for the given
    transaction type, sorted by total descending — this is what
    drives the category breakdown bars on the dashboard.
    """
    totals = {}
    for t in transactions:
        if t["type"] != txn_type:
            continue
        totals[t["category"]] = totals.get(t["category"], 0) + t["amount"]

    grand_total = sum(totals.values())
    if grand_total == 0:
        return []

    breakdown = [
        {
            "category": category,
            "total": round(amount, 2),
            "pct": round(amount / grand_total * 100, 1),
        }
        for category, amount in totals.items()
    ]
    breakdown.sort(key=lambda x: x["total"], reverse=True)
    return breakdown
