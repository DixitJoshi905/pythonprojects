"""
Expense Tracker Project (Functional)
-----------------------------------
Features:
- Add expenses
- Save to CSV
- Load from CSV
- Monthly spending analysis
- Visual charts using matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os


# ============================================================
# DATA HANDLING
# ============================================================

def load_expenses(filename="expenses.csv"):
    """Load CSV if exists, otherwise create empty table."""
    if os.path.exists(filename):
        return pd.read_csv(filename)
    return pd.DataFrame(columns=["Amount", "Category", "Description", "Date"])


def save_expenses(df, filename="expenses.csv"):
    """Save expenses to CSV."""
    df.to_csv(filename, index=False)


def add_expense(df, amount, category, description="", date=None):
    """Add a new expense record."""
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")

    row = {
        "Amount": float(amount),
        "Category": category,
        "Description": description,
        "Date": date
    }

    return pd.concat([df, pd.DataFrame([row])], ignore_index=True)


# ============================================================
# ANALYTICS
# ============================================================

def total_spent(df):
    return df["Amount"].sum()


def monthly_spending(df):
    df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M")
    return df.groupby("Month")["Amount"].sum()


def category_spending(df):
    return df.groupby("Category")["Amount"].sum()


# ============================================================
# VISUALIZATION
# ============================================================

def show_category_chart(df):
    totals = category_spending(df)
    plt.figure(figsize=(8, 5))
    totals.plot(kind="bar")
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount ($)")
    plt.tight_layout()
    plt.show()


def show_monthly_trend(df):
    monthly = monthly_spending(df)
    plt.figure(figsize=(8, 5))
    monthly.plot(kind="line", marker="o")
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount ($)")
    plt.tight_layout()
    plt.show()


def show_expense_distribution(df):
    totals = category_spending(df)
    plt.figure(figsize=(6, 6))
    totals.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Expense Distribution by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()


# ============================================================
# CLI MENU
# ============================================================

def main():
    expenses = load_expenses()

    while True:
        print("\n==== EXPENSE TRACKER ====")
        print("1. Add Expense")
        print("2. View Total Spending")
        print("3. Show Category Spending Chart")
        print("4. Show Monthly Trend Chart")
        print("5. Show Expense Distribution Pie Chart")
        print("6. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = input("Amount: ")
            category = input("Category: ")
            description = input("Description: ")
            date = input("Date (YYYY-MM-DD) leave blank for today: ")

            date = date if date else None
            expenses = add_expense(expenses, amount, category, description, date)
            print("Expense added.")

        elif choice == "2":
            print("Total Spent: $", total_spent(expenses))

        elif choice == "3":
            show_category_chart(expenses)

        elif choice == "4":
            show_monthly_trend(expenses)

        elif choice == "5":
            show_expense_distribution(expenses)

        elif choice == "6":
            save_expenses(expenses)
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()