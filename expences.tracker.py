import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "expenses.json"


class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("750x500")
        self.root.configure(bg="#1e1e1e")

        self.expenses = self.load_expenses()

        title = tk.Label(
            root,
            text="Expense Tracker",
            font=("Arial", 22, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        title.pack(pady=10)

        form_frame = tk.Frame(root, bg="#1e1e1e")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Amount", font=("Arial", 12), bg="#1e1e1e", fg="white").grid(row=0, column=0, padx=10, pady=5)
        self.amount_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.amount_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Category", font=("Arial", 12), bg="#1e1e1e", fg="white").grid(row=0, column=2, padx=10, pady=5)
        self.category_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.category_entry.grid(row=0, column=3, padx=10, pady=5)

        tk.Label(form_frame, text="Description", font=("Arial", 12), bg="#1e1e1e", fg="white").grid(row=1, column=0, padx=10, pady=5)
        self.description_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.description_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Date", font=("Arial", 12), bg="#1e1e1e", fg="white").grid(row=1, column=2, padx=10, pady=5)
        self.date_entry = tk.Entry(form_frame, font=("Arial", 12))
        self.date_entry.grid(row=1, column=3, padx=10, pady=5)

        button_frame = tk.Frame(root, bg="#1e1e1e")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add Expense", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                  command=self.add_expense).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Delete Selected", font=("Arial", 12, "bold"), bg="#f44336", fg="white",
                  command=self.delete_expense).grid(row=0, column=1, padx=10)

        tk.Button(button_frame, text="Show Total", font=("Arial", 12, "bold"), bg="#2196F3", fg="white",
                  command=self.show_total).grid(row=0, column=2, padx=10)

        self.total_label = tk.Label(root, text="Total Spent: ₹0", font=("Arial", 14, "bold"), bg="#1e1e1e", fg="white")
        self.total_label.pack(pady=10)

        columns = ("Amount", "Category", "Description", "Date")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=12)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.pack(pady=10, fill="both", expand=True)

        self.refresh_tree()

    def load_expenses(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []

    def save_expenses(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self):
        amount = self.amount_entry.get().strip()
        category = self.category_entry.get().strip()
        description = self.description_entry.get().strip()
        date = self.date_entry.get().strip()

        if not amount or not category or not description or not date:
            messagebox.showerror("Input Error", "Please fill all fields.")
            return

        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror("Input Error", "Amount must be a number.")
            return

        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        }

        self.expenses.append(expense)
        self.save_expenses()
        self.refresh_tree()
        self.clear_entries()
        messagebox.showinfo("Success", "Expense added successfully.")

    def delete_expense(self):
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning("Warning", "Please select an expense to delete.")
            return

        index = self.tree.index(selected_item[0])
        del self.expenses[index]
        self.save_expenses()
        self.refresh_tree()
        messagebox.showinfo("Success", "Expense deleted successfully.")

    def show_total(self):
        total = sum(expense["amount"] for expense in self.expenses)
        self.total_label.config(text=f"Total Spent: ₹{total:.2f}")

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for expense in self.expenses:
            self.tree.insert("", "end", values=(
                expense["amount"],
                expense["category"],
                expense["description"],
                expense["date"]
            ))

        self.show_total()

    def clear_entries(self):
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()