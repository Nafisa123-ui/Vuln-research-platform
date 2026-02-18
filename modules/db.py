import sqlite3

def connect():
    return sqlite3.connect("database/vuln.db")

def get_all():
    db = connect()
    data = db.execute("SELECT * FROM vulnerabilities ORDER BY date DESC").fetchall()
    db.close()
    return data

def get_one(id):
    db = connect()
    data = db.execute("SELECT * FROM vulnerabilities WHERE id=?", (id,)).fetchone()
    db.close()
    return data

def insert(data):
    db = connect()
    db.execute("""INSERT INTO vulnerabilities
    (title,description,severity,impact,poc,remediation)
    VALUES (?,?,?,?,?,?)""", data)
    db.commit()
    db.close()
