from flask import Flask, render_template,request , redirect, url_for
import sqlite3

app  = Flask(__name__)


def get_db():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''
         CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL
                 )
                ''')
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = get_db()
    expenses = conn.execute("SELECT * FROM expenses").fetchall()
    total = conn.execute("SELECT SUM(amount) FROM expenses").fetchone()[0]
    conn.close()
    if total is None:
        total = 0
    return render_template("index.html",expenses = expenses,total = total)

@app.route("/add",methods=["POST"])
def add_expense():
    name = request.form["name"]
    amount = request.form["amount"]
    category = request.form["category"]
    conn = get_db()
    conn.execute("INSERT INTO expenses (name,amount,category) VALUES (?,?,?)",(name,amount,category))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

@app.route("/delete/<int:id>",methods=["POST"])
def delete_expense(id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?",(id,))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
