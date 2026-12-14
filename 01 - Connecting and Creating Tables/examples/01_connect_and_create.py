import sqlite3
conn = sqlite3.connect("college.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS student11(
id INTEGER PRIMARY KEY,
name TEXT,
course TEXT,
marks INTEGER)
""")

conn.commit()

cursor.execute("""
INSERT INTO student11(name, course, marks)
VALUES (?, ?, ?)
""", ("Ali", "AI&DS", 87))
student11 = [("Sara", "IT", 78), ("David", "BIS", 67)]

cursor.executemany("""
INSERT INTO student11 (name, course, marks)
VALUES (?, ?, ?)""", student11)

conn.commit()

cursor.execute("SELECT * FROM student11")

records = cursor.fetchall()

for record in records:
    print(record)