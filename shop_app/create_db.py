import sqlite3

conn = sqlite3.connect("shop.db")

conn.execute("""
CREATE TABLE if not exists products (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
price INTEGER
)
""")
conn.commit()
conn.close()

print("Database created")
