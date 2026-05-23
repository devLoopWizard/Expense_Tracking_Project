from fastapi import FastAPI,HTTPException
from Backend import db_helper
from typing import List
from pydantic import BaseModel
from datetime import date

app = FastAPI()

class ExpenseRequest(BaseModel):
    amount: float
    category: str
    notes: str

class AnalyticsDate(BaseModel):
    start_date: date
    end_date: date
@app.get("/get_data/{expense_date}",response_model=List[ExpenseRequest])
def fetch_expenses_bydate(expense_date: date):
    with db_helper.get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expense_manager.expenses where expense_date = %s",(expense_date,))
        expenses = cursor.fetchall()
        if expenses is None:
            raise HTTPException(status_code=500,detail="No expenses found")
    return expenses

@app.post("/get_data/{expense_date}")
def update_expenses(expense_date: date, expenses: List[ExpenseRequest]):
    with db_helper.get_db_cursor(commit=True) as cursor:
        # Delete existing expenses for this date
        cursor.execute(
            "DELETE FROM expense_manager.expenses WHERE expense_date = %s",
            (expense_date,)
        )

        # Insert new expenses
        for expense in expenses:
            cursor.execute(
                "INSERT INTO expense_manager.expenses(expense_date,amount,category,notes) VALUES (%s,%s,%s,%s)",
                (expense_date, expense.amount, expense.category, expense.notes)
            )

    return {"message": f"Updated {len(expenses)} expense(s) for {expense_date}"}

@app.post("/get_expenses/{expense_date}")
def insert_expenses(expense_date: date, expenses: List[ExpenseRequest]):

        with db_helper.get_db_cursor(commit=True) as cursor:
            for expense in expenses:
                cursor.execute(
                    "INSERT INTO expense_manager.expenses(expense_date,amount,category,notes) VALUES (%s,%s,%s,%s)",
                 (expense_date, expense.amount, expense.category, expense.notes)
             )

@app.post("/analytics")
def analytics(expense_dates : AnalyticsDate):
    with db_helper.get_db_cursor() as cursor:
      cursor.execute("""SELECT category, SUM(amount) as total,( SUM(amount) /(SELECT SUM(amount) FROM expense_manager.expenses WHERE expense_date BETWEEN %s AND %s)) * 100 AS percentage FROM expense_manager.expenses WHERE expense_date BETWEEN %s AND %s GROUP BY category;""",
            (expense_dates.start_date, expense_dates.end_date, expense_dates.start_date, expense_dates.end_date)
            )
      expenses = cursor.fetchall()
      if expenses is None:
            raise HTTPException(status_code=500,detail="No expenses found")

      return expenses


