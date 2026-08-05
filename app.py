"""
Flask app — reuses the tested storage.py and analytics.py modules,
just renders results as HTML instead of printing.
"""
from flask import Flask, render_template, request, redirect, url_for
from datetime import date

import config
from core import storage
from core.analytics import calculate_summary, category_breakdown

app = Flask(__name__)
storage.init_db()


@app.route("/")
def index():
    transactions = storage.list_transactions()
    summary = calculate_summary(transactions)
    expense_breakdown = category_breakdown(transactions, "expense")
    income_breakdown = category_breakdown(transactions, "income")

    return render_template(
        "index.html",
        transactions=transactions,
        summary=summary,
        expense_breakdown=expense_breakdown,
        income_breakdown=income_breakdown,
        categories=config.CATEGORIES,
        today=date.today().isoformat(),
        error=request.args.get("error"),
    )


@app.route("/add", methods=["POST"])
def add():
    try:
        storage.add_transaction(
            txn_date=request.form.get("date", "").strip(),
            description=request.form.get("description", ""),
            category=request.form.get("category", ""),
            txn_type=request.form.get("type", ""),
            amount=float(request.form.get("amount", 0) or 0),
        )
    except (ValueError, TypeError) as exc:
        return redirect(url_for("index", error=str(exc)))

    return redirect(url_for("index"))


@app.route("/delete/<int:txn_id>", methods=["POST"])
def delete(txn_id):
    storage.delete_transaction(txn_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
