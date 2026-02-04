import tkinter as tk
from tkinter import messagebox
from library import Library

lib = Library()

def add_book():
    lib.add_book(
        book_id_entry.get(),
        title_entry.get(),
        author_entry.get(),
        int(copies_entry.get())
    )
    messagebox.showinfo("Success", "Book added")

def show_books():
    output.delete("1.0", tk.END)
    from db import get_connection
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        output.insert(tk.END, f"{row}\n")
    conn.close()


root = tk.Tk()
root.title("Library Management System")
root.geometry("500x500")


tk.Label(root, text="Book ID").pack()
book_id_entry = tk.Entry(root)
book_id_entry.pack()


tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root)
title_entry.pack()

tk.Label(root, text="Author").pack()
author_entry = tk.Entry(root)
author_entry.pack()

tk.Label(root, text="Copies").pack()
copies_entry = tk.Entry(root)
copies_entry.pack()


tk.Button(root, text="Add Book", command=add_book).pack(pady=5)
tk.Button(root, text="Show Books", command=show_books).pack(pady=5)


output = tk.Text(root, height=10)
output.pack()

root.mainloop()

