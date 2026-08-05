# Personal Finance Ledger

A personal finance tracker styled as a physical receipt — perforated
edges, dashed dividers, a barcode header, red ink for expenses, green
for income. Built to look distinctive, not like a generic dashboard
template.

## How it works

Log a transaction (income or expense, with a category, date, and
amount), and the ledger recalculates in real time: total income,
total expense, net balance, and a category breakdown showing where
your money is actually going, sorted by size. Every number on the
page comes from real stored data in SQLite — nothing is mocked.

## What I verified before calling this done

- **Storage layer**: add/list/delete transactions, correct ordering
  (most recent first), and validation — negative amounts, invalid
  transaction types, and empty descriptions are all rejected with
  clear errors rather than silently corrupting the database.
- **Analytics math**: tested against known values — summed a sample
  set of transactions by hand and confirmed the code's totals,
  balance, and category percentages matched exactly. Also confirmed
  the empty-transactions case doesn't crash with a division-by-zero.
- **The full web app**, via Flask's test client: empty-state
  rendering, adding both income and expense transactions, invalid
  input (negative amount, non-numeric amount) showing a friendly
  error instead of a 500 crash, deleting a transaction (including
  deleting a nonexistent id gracefully), and static file serving.
- **Visually rendered the live page** and checked the math by eye
  against the seeded sample data — income, expense, balance, and
  category percentages all confirmed correct on the actual rendered
  output, not just in test assertions.

## Project structure

```
finance-tracker/
├── app.py                     # Flask entry point
├── config.py                  # categories, database path
├── core/
│   ├── storage.py                # SQLite persistence
│   └── analytics.py               # totals, balance, category breakdown math
├── templates/
│   ├── base.html
│   └── index.html                 # the ledger page
├── static/
│   └── style.css                   # the receipt-paper design
└── data/                            # finance.db lives here (created on first run)
```

## How to run it

```bash
python -m venv venv
venv\Scripts\activate       # on Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5001** in your browser.

## Getting a live link for LinkedIn

A screenshot doesn't show that it's a real working app — a live link
does. Here's the fastest legitimate free path:

### Option A: Render.com (recommended — simplest free option)
1. Push this project to a GitHub repo
2. Go to render.com, sign in with GitHub, click "New Web Service"
3. Select your repo. Set:
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `gunicorn app:app` (see note below)
4. Deploy — Render gives you a free `yourapp.onrender.com` URL

**One thing to add first:** Render's free tier needs a production
server, not Flask's built-in dev server. Add `gunicorn` to
`requirements.txt` and I can adjust `app.py` for you — just ask.

**Also worth knowing:** Render's free tier has an ephemeral
filesystem — your SQLite database resets on redeploy/restart. Fine
for a demo (seed it with a few sample transactions after deploying),
not fine as real persistent storage. If you want real persistence,
that needs a paid tier or an external database — let me know if you
want to go that route instead.

### Option B: PythonAnywhere (simpler for beginners, persistent storage)
Their free tier keeps your SQLite file persistent between visits,
unlike Render's free tier — better if you want the demo data to
actually stick around. Slightly more manual setup (no auto-deploy
from GitHub on the free tier), but well-documented for Flask apps.

## Posting it on LinkedIn

Once deployed, here's a draft caption:

> I built a finance tracker that doesn't look like every other
> dashboard — styled as an actual receipt, right down to the
> perforated edges and barcode.
>
> Log income and expenses, and it recalculates your balance and
> category breakdown in real time — Flask backend, SQLite storage,
> fully tested (validation, error handling, the underlying math all
> checked against known values before I trusted it).
>
> Live demo: [your link] — try it yourself.
>
> #Python #Flask #WebDevelopment #FullStack

Want me to help you write the Render deployment config (a
`Procfile`/gunicorn setup) right now so you can deploy today instead
of figuring that out separately?

## Limitations worth knowing (and worth saying in interviews)

- **No authentication** — this is a single-user local/demo app;
  anyone with the link can add or delete entries. Fine for a personal
  demo, not for anything real without adding auth.
- **No editing, only add/delete** — correcting a typo means deleting
  and re-adding rather than an in-place edit.
- **No multi-currency support** — amounts are just numbers, no
  currency symbol logic beyond the `$` styling.
- **No date-range filtering** — the transaction log always shows
  everything; a real product would want to filter by month/year.

## Ideas to extend this
- Add authentication so multiple people could use it with separate data
- Add an edit-in-place option instead of delete-and-re-add
- Add a monthly trend chart (Chart.js) showing balance over time
- Add CSV export of transactions
