# Personal Expense Manager

A simple command-line application built with Python to manage and track personal expenses.

## Features

- Add new expenses with amount, category, and date.
- Display all recorded expenses.
- Sort expenses from highest to lowest.
- Calculate total expenses.
- Search expenses by date.
- Store expense records in a CSV file.
- Read and process expense data using Pandas.
- Automatically create CSV headers when needed.

## Technologies Used

- Python
- Pandas
- CSV
- Object-Oriented Programming (OOP)

## Project Structure

```text
Personal-Expense-Manager/
│
├── main.py
│
├── helper/
│   └── cost_helper.py
│
├── menu/
│   └── cost_menu.py
│
├── models/
│   └── cost.py
│
├── system/
│   ├── time.py
│   └── in_csv.py
│
└── data/
    └── data.csv
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Personal-Expense-Manager
```

3. Install the required library:

```bash
pip install pandas
```

## Usage

Run the application:

```bash
python main.py
```

You can use the menu to:

1. Add a new expense.
2. Display all expenses.
3. Calculate total expenses.
4. Search expenses by date.
5. Exit the application.

## Data Storage

All expense records are stored in a CSV file (`data/data.csv`).

Pandas is used to read, write, and process expense data.

## Future Improvements

- Calculate expenses by category.
- Add monthly expense reports.
- Validate date formats.
- Improve error handling.

## Author

Developed as a Python practice project to improve programming, problem-solving, and data management skills.
