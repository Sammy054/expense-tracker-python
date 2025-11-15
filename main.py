from db_handler import setup_database
from expense_manager import add_expense, view_expenses, analyze_expenses, delete_expense

def main():
    setup_database()
    while True:
        print("""
=========================================
💸 Expense Tracker & Budget Analyzer
=========================================
1️⃣ Add Expense
2️⃣ View All Expenses
3️⃣ Analyze by Category
4️⃣ Delete Expense
5️⃣ Exit
""")
        choice = input("Enter your choice: ")

        if choice == '1':
            category = input("Enter category (Food/Travel/Utilities/Other): ")
            description = input("Enter description: ")
            try:
                amount = float(input("Enter amount (₹): "))
                add_expense(category, description, amount)
            except ValueError:
                print("❌ Invalid amount entered!")
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            analyze_expenses()
        elif choice == '4':
            try:
                exp_id = int(input("Enter expense ID to delete: "))
                delete_expense(exp_id)
            except ValueError:
                print("❌ Invalid ID entered!")
        elif choice == '5':
            print("\n👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, please try again.")

if __name__ == "__main__":
    main()
