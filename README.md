# Expense-tracker
A simple desktop Expense Tracker built with Python and Tkinter.
This app lets you add expenses with amount, category, description, and date, view them in a table, delete entries, and see the total amount spent. Data is saved in a JSON file so your expenses stay even after closing the app.

## Features

- GUI built with Tkinter
- Add new expenses (amount, category, description, date)
- View all expenses in a table
- Delete selected expense
- View total money spent
- Data stored locally in a JSON file (expenses.json)

## Tech Stack

- Python 3
- Tkinter (GUI)
- JSON (for data storage)

## Project Structure

```text
tkinter-expense-tracker/
├── expense_tracker_gui.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

1. Make sure Python 3 is installed.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python expense_tracker_gui.py
```

A window will open where you can start adding and managing your expenses.

## How It Works

- All expenses are stored as a list of dictionaries.
- Data is saved and loaded from `expenses.json`.
- The app uses a Tkinter `Treeview` widget to display expenses in tabular form.

## Future Improvements

- Edit existing expenses
- Filter by category or date
- Monthly reports and charts
- Dark / light theme switch

## Author
Salman Quadri
