import sqlite3

conn = sqlite3.connect("books.db")
c = conn.cursor()

c.execute("""CREATE TABLE if not exists books(    
    title TEXT, 
    pages INTEGER
)
""")

# c.execute("INSERT INTO books VALUES ('Are You Bad?', 745)")

# conn.commit()

# c.execute("DELETE FROM books WHERE title = ?", ("Are You Bad?",))
# conn.commit()
# c.execute("SELECT * FROM books")
# print(c.fetchall())

# books = [
#     ("The Digging-est Dog", 731),
#     ("Goodnight Moon", 310),
#     ("The Giving Tree", 245),
# ]
# c.executemany("INSERT INTO books VALUES (?, ?)", books)
# conn.commit()

# c.execute("SELECT * FROM books")
# c.execute("SELECT * FROM books LIMIT 1")
# c.execute("SELECT rowid, * FROM books LIMIT 1")
# c.execute("SELECT rowid, * FROM books WHERE title = 'The Giving Tree'")
c.execute("UPDATE books SET pages=1001 WHERE rowid = '5' AND title='The Giving Tree'")
# data = c.fetchone()
c.execute("SELECT rowid, * FROM books WHERE title = 'The Giving Tree'")
data = c.fetchall()
print(data)
