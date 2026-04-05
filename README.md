 Expense Tracker
A simple Flask + SQLite web app to log and manage daily expenses.
Features

Add / delete expenses with name, amount & category
Live total spend display
Categories: Food, Transport, Shopping, Bills, Other

Tech Stack

Backend: Python, Flask
Database: SQLite
Frontend: HTML, CSS (Jinja2)

Project Structure
expense tracker/
├── app.py
├── expenses.db
├── static/style.css
└── templates/index.html


Getting Started
bashgit clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
pip install flask
python app.py
Visit http://127.0.0.1:5000
Notes

DB is auto-created on first run
Currency shown in ₹ (INR) — edit index.html to change
Set debug=False before deploying
