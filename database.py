import sqlite3
import utilities as utl

class Database:

    def __init__(self):
        # Create a connect with db
        self.conn = sqlite3.connect("expense_tracker.db")
        # Create a cursor
        self.cursor = self.conn.cursor()

    def create_table(self):
        # Create table IF NOT EXISTS
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT,
                    category TEXT,
                    amount REAL,
                    payment_mode TEXT,
                    note TEXT
            )
        """)
        # commit to db
        self.conn.commit()

    def add_data(self):
        # Create data tuple
        single_record = utl.Utilities.get_user_input()
        # Query to add single record
        self.cursor.execute("""
            INSERT INTO expenses (date, category, amount, payment_mode, note) VALUES (?,?,?,?,?)
        """, single_record)
        # Commit to db
        self.conn.commit()
        # Show success message
        print("Expense record added successfully!")

    def view_expense(self):
        self.cursor.execute("SELECT * FROM expenses")
        records = self.cursor.fetchall()
        for record in records:
            print(f"S.No.: {record[0]} | Date: {record[1]} | Category: {record[2]} | Amount: {record[3]} | Payment Mode: {record[4]} | Note: {record[5]}")

    def delete_expense_record(self):
        record_id = input("Enter serial number to delete: ")
        self.cursor.execute("DELETE FROM expenses WHERE id = (?)", record_id)
        print(f"Serial number {record_id} has been successfully deleted.")
        self.view_expense()

    def close_connection(self):
        # close the connection
        self.conn.close()
        print("Connection closed successfully!")

