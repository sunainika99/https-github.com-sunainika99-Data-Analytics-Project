from flask import Flask, render_template
from pathlib import Path
import sqlite3

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent.parent / "database" / "project.db"


def get_db_connection():
    # Read-only mode: the website can never change or create the database
    conn = sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    return render_template("index.html", show_records=False, show_summary=False)


@app.route("/records")
def records():
    conn = get_db_connection()
    try:
        orders = conn.execute(
            "SELECT order_id, order_date, category, status, total "
            "FROM orders ORDER BY order_date"
        ).fetchall()
        by_category = conn.execute(
            "SELECT category, ROUND(SUM(total), 2) AS total_value "
            "FROM orders GROUP BY category ORDER BY total_value DESC"
        ).fetchall()
    finally:
        conn.close()

    return render_template(
        "index.html",
        show_records=True,
        show_summary=False,
        orders=orders,
        chart_labels=[row["category"] for row in by_category],
        chart_values=[row["total_value"] for row in by_category],
    )


# Bonus: grouped result on button click
@app.route("/summary")
def summary():
    conn = get_db_connection()
    try:
        summary_rows = conn.execute(
            "SELECT status, COUNT(*) AS orders, "
            "ROUND(SUM(total), 2) AS total_value, ROUND(AVG(total), 2) AS avg_total "
            "FROM orders GROUP BY status ORDER BY orders DESC"
        ).fetchall()
    finally:
        conn.close()

    return render_template(
        "index.html", show_records=False, show_summary=True, summary_rows=summary_rows
    )


if __name__ == "__main__":
    app.run(debug=True)