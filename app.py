from flask import Flask, render_template, request, redirect
from models import init_db, add_expense, add_budget, get_total_monthly_spending, get_category_report, check_budget_alert

app = Flask(__name__)

# Initialize DB
init_db()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/add-expense', methods=['GET', 'POST'])
def add_expense_route():
    if request.method == "POST":
        category = request.form['category']
        amount = float(request.form['amount'])
        date = request.form['date']
        add_expense(category, amount, date)

        alert = check_budget_alert(category)
        return render_template("add_expense.html", alert=alert)

    return render_template("add_expense.html", alert=None)

@app.route('/set-budget', methods=['GET', 'POST'])
def set_budget_route():
    if request.method == "POST":
        category = request.form['category']
        amount = float(request.form['amount'])
        month = request.form['month']
        add_budget(category, amount, month)
        return redirect('/')
    return render_template("set_budget.html")

@app.route('/report')
def report():
    total = get_total_monthly_spending()
    category_report = get_category_report()
    return render_template("report.html", total=total, category_report=category_report)

if __name__ == "__main__":
    app.run(debug=True)
