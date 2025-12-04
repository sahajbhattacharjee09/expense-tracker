import sqlite3
from datetime import datetime

DB_NAME = "database.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    c = conn.cursor()
    
    c.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        amount REAL,
        date TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS budgets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        amount REAL,
        month TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_expense(category, amount, date):
    conn = connect()
    c = conn.cursor()
    c.execute("INSERT INTO expenses (category, amount, date) VALUES (?, ?, ?)",
              (category, amount, date))
    conn.commit()
    conn.close()

def add_budget(category, amount, month):
    conn = connect()
    c = conn.cursor()
    c.execute("INSERT INTO budgets (category, amount, month) VALUES (?, ?, ?)",
              (category, amount, month))
    conn.commit()
    conn.close()

def get_total_monthly_spending():
    conn = connect()
    c = conn.cursor()
    current_month = datetime.now().strftime("%Y-%m")
    c.execute("""
        SELECT SUM(amount) FROM expenses 
        WHERE date LIKE ?
    """, (current_month + "%",))
    total = c.fetchone()[0] or 0
    conn.close()
    return total

def get_category_report():
    conn = connect()
    c = conn.cursor()
    current_month = datetime.now().strftime("%Y-%m")
    c.execute("""
        SELECT category, SUM(amount) 
        FROM expenses 
        WHERE date LIKE ?
        GROUP BY category
    """, (current_month + "%",))
    expenses = c.fetchall()

    c.execute("SELECT category, amount FROM budgets WHERE month = ?", (current_month,))
    budgets = {row[0]: row[1] for row in c.fetchall()}
    
    conn.close()

    report = []
    for cat, spent in expenses:
        budget = budgets.get(cat, 0)
        report.append((cat, spent, budget))
    
    return report

def check_budget_alert(category):
    conn = connect()
    c = conn.cursor()
    current_month = datetime.now().strftime("%Y-%m")

    # total spent
    c.execute("""
        SELECT SUM(amount) FROM expenses 
        WHERE category=? AND date LIKE ?
    """, (category, current_month + "%"))
    spent = c.fetchone()[0] or 0

    # budget
    c.execute("""
        SELECT amount FROM budgets 
        WHERE category=? AND month=?
    """, (category, current_month))
    row = c.fetchone()
    conn.close()

    if not row:
        return None  # no budget set

    budget = row[0]

    if spent > budget:
        return f"⚠️ You exceeded your budget for {category}!"
    elif spent > 0.9 * budget:
        return f"⚠️ Only 10% of your {category} budget is left!"
    
    return None
