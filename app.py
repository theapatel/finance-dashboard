from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

TRANSACTIONS = [
    {"id":1,"date":"2024-11-01","description":"Whole Foods","category":"Groceries","amount":-67.43},
    {"id":2,"date":"2024-11-01","description":"Salary deposit","category":"Income","amount":3200.00},
    {"id":3,"date":"2024-11-02","description":"Netflix","category":"Subscriptions","amount":-15.99},
    {"id":4,"date":"2024-11-03","description":"Uber","category":"Transport","amount":-14.20},
    {"id":5,"date":"2024-11-04","description":"Chipotle","category":"Dining","amount":-12.75},
    {"id":6,"date":"2024-11-05","description":"Spotify","category":"Subscriptions","amount":-9.99},
    {"id":7,"date":"2024-11-06","description":"Con Edison","category":"Utilities","amount":-89.00},
    {"id":8,"date":"2024-11-07","description":"Amazon","category":"Shopping","amount":-43.21},
    {"id":9,"date":"2024-11-08","description":"Starbucks","category":"Dining","amount":-6.45},
    {"id":10,"date":"2024-11-09","description":"Gym membership","category":"Health","amount":-40.00},
    {"id":11,"date":"2024-11-10","description":"Trader Joes","category":"Groceries","amount":-54.12},
    {"id":12,"date":"2024-11-11","description":"Freelance payment","category":"Income","amount":850.00},
    {"id":13,"date":"2024-11-12","description":"Metro card","category":"Transport","amount":-33.00},
    {"id":14,"date":"2024-11-13","description":"Sushi restaurant","category":"Dining","amount":-62.00},
    {"id":15,"date":"2024-11-14","description":"Apple iCloud","category":"Subscriptions","amount":-2.99},
    {"id":16,"date":"2024-11-15","description":"Rent","category":"Housing","amount":-1450.00},
    {"id":17,"date":"2024-11-16","description":"Pharmacy","category":"Health","amount":-22.40},
    {"id":18,"date":"2024-11-17","description":"H&M","category":"Shopping","amount":-78.00},
    {"id":19,"date":"2024-11-18","description":"Whole Foods","category":"Groceries","amount":-91.33},
    {"id":20,"date":"2024-11-19","description":"Lyft","category":"Transport","amount":-18.50},
    {"id":21,"date":"2024-11-20","description":"Electric bill","category":"Utilities","amount":-54.00},
    {"id":22,"date":"2024-11-21","description":"LinkedIn Premium","category":"Subscriptions","amount":-39.99},
    {"id":23,"date":"2024-11-22","description":"Thai restaurant","category":"Dining","amount":-38.00},
    {"id":24,"date":"2024-11-23","description":"Venmo from Alex","category":"Income","amount":120.00},
    {"id":25,"date":"2024-11-24","description":"Target","category":"Shopping","amount":-110.45},
    {"id":26,"date":"2024-11-25","description":"Doctor visit","category":"Health","amount":-30.00},
    {"id":27,"date":"2024-11-26","description":"Airbnb","category":"Housing","amount":-210.00},
    {"id":28,"date":"2024-11-27","description":"Gas","category":"Transport","amount":-48.00},
    {"id":29,"date":"2024-11-28","description":"Grocery outlet","category":"Groceries","amount":-39.20},
    {"id":30,"date":"2024-11-29","description":"Salary deposit","category":"Income","amount":3200.00},
]

BUDGET = {
    "Groceries": 300, "Dining": 200, "Transport": 150,
    "Subscriptions": 80, "Shopping": 200, "Health": 100,
    "Utilities": 150, "Housing": 1500
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/transactions')
def get_transactions():
    return jsonify(TRANSACTIONS)

@app.route('/api/summary')
def get_summary():
    income = sum(t['amount'] for t in TRANSACTIONS if t['amount'] > 0)
    expenses = abs(sum(t['amount'] for t in TRANSACTIONS if t['amount'] < 0))
    by_category = {}
    for t in TRANSACTIONS:
        if t['amount'] < 0:
            cat = t['category']
            by_category[cat] = by_category.get(cat, 0) + abs(t['amount'])
    budget_status = {cat: {"spent": round(by_category.get(cat, 0), 2), "budget": bgt, "pct": round(by_category.get(cat, 0) / bgt * 100)} for cat, bgt in BUDGET.items()}
    savings_rate = round((income - expenses) / income * 100, 1) if income > 0 else 0
    return jsonify({
        "income": round(income, 2),
        "expenses": round(expenses, 2),
        "net": round(income - expenses, 2),
        "savings_rate": savings_rate,
        "by_category": {k: round(v, 2) for k, v in by_category.items()},
        "budget_status": budget_status
    })

if __name__ == '__main__':
    app.run(debug=True)
