from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB = "coffee.db"

COFFEES = ["Espresso", "Cappuccino", "Latte", "Mocha", "Americano"]


def get_db():
    conn = sqlite3.connect(DB, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS items ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, "
        "votes INTEGER NOT NULL DEFAULT 0)"
    )
    count = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
    if count == 0:
        for name in COFFEES:
            conn.execute("INSERT INTO items (name, votes) VALUES (?, 0)", (name,))
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/items", methods=["GET"])
def list_items():
    conn = get_db()
    rows = conn.execute("SELECT * FROM items ORDER BY votes DESC, id ASC").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = get_db()
    cur = conn.execute("UPDATE items SET votes = votes + 1 WHERE id = ?", (item_id,))
    conn.commit()
    if cur.rowcount == 0:
        conn.close()
        return jsonify({"error": "Item not found"}), 404
    row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    return jsonify(dict(row)), 200


init_db()

if __name__ == "__main__":
    app.run(debug=True)