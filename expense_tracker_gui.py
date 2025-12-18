import csv
from datetime import datetime
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

FILE_NAME = "expenses.csv"

# ---------- FUNCTIONS ----------

def add_expense():
    try:
        amount = float(amount_entry.get())
        category = category_entry.get()
        description = description_entry.get()
        date = datetime.now().strftime("%Y-%m-%d")

        with open(FILE_NAME, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        messagebox.showinfo("Success", "Expense added successfully!")

        amount_entry.delete(0, tk.END)
        category_entry.delete(0, tk.END)
        description_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid amount")


def show_chart():
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            data = list(reader)

            if not data:
                messagebox.showinfo("Info", "No expenses found")
                return

            category_totals = {}
            for row in data:
                category = row[1]
                amount = float(row[2])
                category_totals[category] = category_totals.get(category, 0) + amount

            plt.bar(category_totals.keys(), category_totals.values())
            plt.xlabel("Category")
            plt.ylabel("Amount")
            plt.title("Expense Chart")
            plt.show()

    except FileNotFoundError:
        messagebox.showerror("Error", "No data file found")


# ---------- GUI WINDOW ----------

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x350")

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Description").pack()
description_entry = tk.Entry(root)
description_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=10)
tk.Button(root, text="Show Chart", command=show_chart).pack(pady=5)

root.mainloop()
