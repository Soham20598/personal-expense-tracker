
import sqlite3

def create_database():
    connection = sqlite3.connect("expenses.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_expense(description, amount, category, date):
    connection = sqlite3.connect("expenses.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO expenses (description, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (description, amount, category, date))

    connection.commit()
    connection.close()


def get_expenses():
    connection = sqlite3.connect("expenses.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")

    data = cursor.fetchall()

    connection.close()

    return data
