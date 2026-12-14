
import requests
import sqlite3

# 1. Fetch data from API
url = "https://openlibrary.org/search.json?q=python"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

# 2. Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# 3. Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

# 4. Insert API data into database
for book in data["docs"][:20]:

    title = book.get("title", "Unknown")
    author = ", ".join(book.get("author_name", ["Unknown"]))
    year = book.get("first_publish_year")

    cursor.execute("""
    INSERT INTO books (title, author, publication_year)
    VALUES (?, ?, ?)
    """, (title, author, year))

connection.commit()

# 5. Retrieve and display data
cursor.execute("SELECT * FROM books")

books = cursor.fetchall()

print("\nBook Details:")

for book in books:
    print(book)

connection.close()
