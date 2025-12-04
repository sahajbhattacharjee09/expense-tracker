# Expense Tracker (Flask + SQLite)

A minimal expense-tracking application built with Flask and SQLite.
Users can log expenses, set monthly budgets, generate month-based reports, and receive alerts when budgets are exceeded or nearly exhausted.

## Features Implemented

### Expense Management

* Add expenses with category, amount, and date.
* Categories include Food, Transport, Entertainment, Shopping, and Others.
* Expenses stored in SQLite using direct SQL queries.

### Budget Management

* Set monthly budgets for each category.
* Supports separate budgets for each month.
* Validates and compares spending against assigned budgets.

### Budget Alerts

* Exceeded budget alert when spending is higher than the assigned budget.
* Low-budget alert when only 10% of the budget remains.

### Reporting

* Total monthly spending.
* Category-wise breakdown showing:

  * Spent
  * Budget
  * Amount Left (Budget − Spent)
* Ability to select any month (YYYY-MM) to view the corresponding report.

### Backend Architecture

* `models.py` contains all database-related functions.
* `app.py` contains routing, form handling, and view logic.
* Clean SQL-based implementation for maintainability.

## Project Structure

```
expense-tracker/
│
├── app.py
├── models.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── add_expense.html
│   ├── set_budget.html
│   └── report.html
│
├── static/
│   └── style.css
│
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/sahajbhattacharjee09/expense-tracker.git
cd expense-tracker
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Access in browser

```
http://127.0.0.1:5000
```

## Docker Setup

### 1. Build Docker image

Create a `Dockerfile` (if not already present):

```
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "app.py"]
```

Then build the image:

```bash
docker build -t expense-tracker .
```

### 2. Run container

```bash
docker run -p 5000:5000 expense-tracker
```

### 3. Access in browser

```
http://localhost:5000
```
