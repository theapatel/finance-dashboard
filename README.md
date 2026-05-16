# FinLens — Personal Finance Dashboard

A clean, interactive dashboard for tracking income, expenses, and savings rate — built because most budgeting apps are bloated and overwhelming. FinLens shows what matters in one screen.

## Problem
People don't budget because existing tools have too much friction. I wanted to build the simplest possible view of "how am I doing this month?" — income vs expenses, where the money went, and whether I'm on budget.

## Features
- Real-time income/expense/savings metrics
- Spending breakdown by category (doughnut chart)
- Budget progress bars with overspend warnings
- Transaction feed with category tagging
- REST API backend — ready to connect to Plaid or any bank data source

## Tech stack
- **Backend:** Python / Flask
- **Frontend:** Vanilla JS + Chart.js
- **Architecture:** Decoupled API + SPA frontend

## Run locally
```bash
pip install -r requirements.txt
python app.py
# Visit http://localhost:5000
```

## What I'd build next
- Plaid API integration for real bank data
- Month-over-month comparison view
- Anomaly detection ("you spent 3x more on dining this month")
- Export to CSV/PDF

## Why I built this
Managing money as a student/young professional is hard. I wanted a tool that gives an honest picture of where your money is going without requiring a spreadsheet or a $10/month subscription.
