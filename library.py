from db import get_connection
from book import Book
from member import Member

class Library:
    def add_book(self, book_id, title, author, copies=1):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT copies FROM books WHERE book_id=%s", (book_id,))
        result = cursor.fetchone()

        if result:
            cursor.execute(
                "UPDATE books SET copies = copies + %s WHERE book_id=%s",
                (copies, book_id)
            )
        else:
            cursor.execute(
                "INSERT INTO books VALUES (%s, %s, %s, %s)",
                (book_id, title, author, copies)
            )

        conn.commit()
        conn.close()

    def display_books(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM books")
        books = cursor.fetchall()

        if not books:
            print("No books available.")
        else:
            for b in books:
                print(Book(*b))

        conn.close()

    def register_member(self, member_id, name):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM members WHERE member_id=%s", (member_id,))
        if cursor.fetchone():
            print("Member already exists!")
        else:
            cursor.execute(
                "INSERT INTO members VALUES (%s, %s)",
                (member_id, name)
            )
            conn.commit()
            print("Member registered successfully")

        conn.close()

    def borrow_book(self, member_id, book_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT copies FROM books WHERE book_id=%s", (book_id,))
        book = cursor.fetchone()

        if not book:
            print("Book not found")
        elif book[0] <= 0:
            print("Book not available")
        else:
            cursor.execute(
                "INSERT INTO borrowed_books VALUES (%s, %s)",
                (member_id, book_id)
            )
            cursor.execute(
                "UPDATE books SET copies = copies - 1 WHERE book_id=%s",
                (book_id,)
            )
            conn.commit()
            print("Book borrowed successfully")

        conn.close()

    def return_book(self, member_id, book_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM borrowed_books WHERE member_id=%s AND book_id=%s",
            (member_id, book_id)
        )

        if cursor.rowcount == 0:
            print("This member didn’t borrow this book")
        else:
            cursor.execute(
                "UPDATE books SET copies = copies + 1 WHERE book_id=%s",
                (book_id,)
            )
            conn.commit()
            print("Book returned successfully")

        conn.close()
