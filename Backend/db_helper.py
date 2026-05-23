from contextlib import contextmanager
import mysql.connector

from Backend.logging_setup import setup_logger

logger=setup_logger('db_helper')

@contextmanager
def get_db_cursor(commit =False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Prakshmi",
        database="expense_manager"
    )

    if connection.is_connected():
        print("Connected")
    else:
        print("Not connected")
    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()

    cursor.close()
    connection.close()

def fetch_cursor_db():
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expense_manager.expenses")
        expenses = cursor.fetchall()
    for expense in expenses:
        print(expense)

def fetch_expenses_bydate(expense_date):
    logger.info(f"Fetching expenses by date: {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expense_manager.expenses where expense_date = %s",(expense_date,))
        expenses = cursor.fetchall()
    for expense in expenses:
        print(expense)

def insert_expenses(expense_date,amount,category,notes):
    logger.info(f"Inserting expense: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expense_manager.expenses(expense_date,amount,category,notes) VALUES (%s,%s,%s,%s)",
            (expense_date,amount,category,notes)
        )
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)

def delete_expenses(expense_date):
    logger.info(f"Deleting expense: {expense_date}")
    with get_db_cursor(commit = True) as cursor:
        cursor.execute(
            "DELETE FROM expense_manager.expenses WHERE expense_date = %s",
            (expense_date,)
        )


def expense_summary(start_date, end_date):
    logger.info(f"Fetching expense summary for start date: {start_date} and end date: {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            """SELECT category, SUM(amount) as total,( SUM(amount) /(SELECT SUM(amount) FROM expense_manager.expenses WHERE expense_date BETWEEN %s AND %s)) * 100 AS percentage FROM expense_manager.expenses WHERE expense_date BETWEEN %s AND %s GROUP BY category;""",
            (start_date, end_date, start_date, end_date)
        )

        expenses = cursor.fetchall()

        for expense in expenses:
            print(expense)

if __name__ == "__main__":
    expenses = fetch_expenses_bydate("2020-08-01")
    print(expenses)
    expense_summary("2024-08-01","2024-08-05")
