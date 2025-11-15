from db_handler import create_connection
import datetime

def add_expense(category, description, amount):
    conn = create_connection()
    cursor = conn.cursor()
    date = datetime.date.today().isoformat()
    cursor.execute("INSERT INTO expenses (category, description, amount, date) VALUES (?, ?, ?, ?)",
                   (category, description, amount, date))
    conn.commit()
    conn.close()
    print(f"\n✅ Expense added successfully: {description} - ₹{amount}")

def view_expenses():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()

    print("\n📘 Expense List:")
    print("-" * 50)
    for row in rows:
        print(f"{row[4]} | {row[1]} | {row[2]} | ₹{row[3]}")
    print("-" * 50)

def analyze_expenses():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    conn.close()

    print("\n📊 Expense Summary by Category:")
    print("-" * 50)
    total = 0
    for row in rows:
        print(f"{row[0]}: ₹{row[1]}")
        total += row[1]
    print("-" * 50)
    print(f"💰 Total Spent: ₹{total}")

def delete_expense(expense_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()
    print(f"\n🗑️ Expense ID {expense_id} deleted successfully.")
