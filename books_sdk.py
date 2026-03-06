from book import Book
import sqlite3
import os.path

db_path = os.path.join(
    os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__))), "books.db"
)


def setup_db():
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        c.execute("""CREATE TABLE if not exists books(title TEXT, pages INTEGER)""")


# conn = sqlite3.connect(db_path)

# c = conn.cursor()

setup_db()


def add_book(book):

    with sqlite3.connect(db_path) as conn:
        # when using a context manager
        # sqlite3 statements will automatically commit
        # don't need to do conn.commit()
        c = conn.cursor()
        c.execute("INSERT INTO books VALUES (?, ?)", (book.title, book.pages))
        return c.lastrowid


# add_book(Book("this is a test book", 260))

# add_book(Book("this is a test book 2", 1000))


def get_books():
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        result = c.execute("SELECT * FROM books").fetchall()
        return [Book(book[0], book[1]) for book in result]


def get_book_by_title(title):
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        result = c.execute("SELECT * FROM books WHERE title = ?", (title,)).fetchone()
        if result:
            return Book(result[0], result[1])
        return None


def delete_book_by_title(title):
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        result = c.execute("DELETE FROM books WHERE title = ?", (title,))
        return c.rowcount


def delete_book(book):
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        result = c.execute(
            "DELETE FROM books WHERE title = ? AND pages = ?", (book.title, book.pages)
        )
        return c.rowcount


thing = get_book_by_title("wrong book")
thing = get_book_by_title("this is a test book")
thing = get_book_by_title("this is a test book 2")
print(thing)

z = delete_book(thing)
print(get_book_by_title("this is a test book 2"))
print(z)
