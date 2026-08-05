"""
Central settings.
"""
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "finance.db")

CATEGORIES = {
    "income": ["Salary", "Freelance", "Gift", "Interest", "Other Income"],
    "expense": ["Food", "Rent", "Transport", "Utilities", "Entertainment",
                "Shopping", "Health", "Education", "Other Expense"],
}
