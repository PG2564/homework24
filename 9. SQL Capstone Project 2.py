import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER,
    title TEXT,
    author TEXT
)
""")

books = [
    (1, 'Python Basics', 'John'),
    (2, 'SQL Master', 'Angela'),
    (3, 'Python Advanced', 'Lisa')
]

cursor.executemany("INSERT INTO books VALUES (?, ?, ?)", books)

conn.commit()

# LIKE operator
cursor.execute("""
SELECT * FROM books
WHERE title LIKE '%Python%'
""")

print(cursor.fetchall())

# DISTINCT
cursor.execute("""
SELECT DISTINCT author
FROM books
""")

print(cursor.fetchall())

conn.close()