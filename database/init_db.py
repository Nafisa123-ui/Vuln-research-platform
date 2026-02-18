import sqlite3, os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/vuln.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS vulnerabilities(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
description TEXT,
methodology TEXT,
cvss_score REAL,
severity TEXT,
impact TEXT,
poc TEXT,
remediation TEXT,
date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database Intialized Successfully")
