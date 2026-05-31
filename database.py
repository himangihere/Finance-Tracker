import sqlite3

def init_db():
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            type TEXT,
            category TEXT,
            amount REAL,
            note TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(date, type_, category, amount, note):
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("INSERT INTO transactions (date, type, category, amount, note) VALUES (?,?,?,?,?)",
              (date, type_, category, amount, note))
    conn.commit()
    conn.close()

def get_all_transactions():
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("SELECT * FROM transactions ORDER BY date DESC")
    rows = c.fetchall()
    conn.close()
    return rows

def delete_transaction(id_):
    conn = sqlite3.connect("data.db")
    c = conn.cursor()
    c.execute("DELETE FROM transactions WHERE id=?", (id_,))
    conn.commit()
    conn.close()