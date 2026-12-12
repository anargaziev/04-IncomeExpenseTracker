# 💰 Income & Expense Tracker

A simple personal finance web app built with Python and Streamlit.
Track your income and expenses, filter by date range, and visualize your spending.

## Features

- Add income and expense records (enter multiple amounts at once, e.g. `10, 25, 7.5` — they are summed automatically)
- Data is saved to a CSV file, so records persist between sessions
- Filter records by a custom date range (From / To)
- Balance summary: total income, total expense, and current balance
- Interactive charts (Plotly): income vs expense pie chart, expenses by category bar chart
- Edit or delete records directly in the table

## Tech Stack

- Python
- Streamlit (web interface)
- Pandas (data handling)
- Plotly (charts)

## How to Run

1. Install the required libraries:

pip install -r requirements.txt

2. Run the app:

streamlit run main.py

3. The app will open in your browser at `localhost:8501`.

## Project Structure

- `main.py` — the main application
- `records.csv` — where the records are stored (created automatically)
- `requirements.txt` — list of dependencies