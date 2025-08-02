from tkinter import *
from tkinter import ttk, messagebox as msg
from controller.book_controller import BookController

class BookView:
    def __init__(self):
        self.win = Tk()
        self.win.title("Book Manager")
        self.win.geometry("1150x600")

        Label(self.win, text="ID").place(x=20, y=20)
        self.book_id = IntVar()
        Entry(self.win, textvariable=self.book_id, width=23).place(x=120, y=20)

        Label(self.win, text="Title").place(x=20, y=70)
        self.title = StringVar()
        Entry(self.win, textvariable=self.title, width=23).place(x=120, y=70)

        Label(self.win, text="Author").place(x=20, y=120)
        self.author = StringVar()
        Entry(self.win, textvariable=self.author, width=23).place(x=120, y=120)

        Label(self.win, text="ISBN").place(x=20, y=170)
        self.isbn = StringVar()
        Entry(self.win, textvariable=self.isbn, width=23).place(x=120, y=170)

        Label(self.win, text="Published Year").place(x=20, y=220)
        self.published_year = IntVar()
        Entry(self.win, textvariable=self.published_year, width=23).place(x=120, y=220)

        Label(self.win, text="Available").place(x=20, y=270)
        self.available = BooleanVar()
        Checkbutton(self.win, variable=self.available).place(x=120, y=270)

        Label(self.win, text="Search by Title").place(x=450, y=20)
        self.search_title = StringVar()
        self.search_title_text = Entry(self.win, textvariable=self.search_title, width=23)
        self.search_title_text.bind("<KeyRelease>", self.search_by_title)
        self.search_title_text.place(x=600, y=20)

        Label(self.win, text="Search by Author").place(x=450, y=60)
        self.search_author = StringVar()
        self.search_author_text = Entry(self.win, textvariable=self.search_author, width=23)
        self.search_author_text.bind("<KeyRelease>", self.search_by_author)
        self.search_author_text.place(x=600, y=60)

        Label(self.win, text="Search by ISBN").place(x=450, y=100)
        self.search_isbn = StringVar()
        self.search_isbn_text = Entry(self.win, textvariable=self.search_isbn, width=23)
        self.search_isbn_text.bind("<KeyRelease>", self.search_by_isbn)
        self.search_isbn_text.place(x=600, y=100)

        Button(self.win, text="Save", command=self.save_click, width=10, height=2).place(x=20, y=350)
        Button(self.win, text="Edit", command=self.edit_click, width=10, height=2).place(x=120, y=350)
        Button(self.win, text="Delete", command=self.delete_click, width=10, height=2).place(x=220, y=350)
        Button(self.win, text="Reset", command=self.reset_form, width=10, height=2).place(x=320, y=350)
        Button(self.win, text="Show Available Books", command=self.show_available_books, width=20).place(x=20, y=420)

        self.table = ttk.Treeview(self.win, columns=[1, 2, 3, 4, 5, 6], show="headings")
        self.table.heading(1, text="ID")
        self.table.heading(2, text="Title")
        self.table.heading(3, text="Author")
        self.table.heading(4, text="ISBN")
        self.table.heading(5, text="Year")
        self.table.heading(6, text="Available")

        self.table.column(1, width=60)
        self.table.column(2, width=150)
        self.table.column(3, width=150)
        self.table.column(4, width=120)
        self.table.column(5, width=100)
        self.table.column(6, width=80)

        self.table.tag_configure("available", background="light green")
        self.table.tag_configure("not", background="pink")
        self.table.bind("<ButtonRelease>", self.select_book)
        self.table.place(x=450, y=150, height=400)

        self.reset_form()

        self.win.mainloop()

    def save_click(self):
        book_controller = BookController()
        status, message = book_controller.save(
            self.book_id.get(),
            self.title.get(),
            self.author.get(),
            self.isbn.get(),
            self.published_year.get(),
            self.available.get()
        )
        if status:
            msg.showinfo("Save", message)
            self.reset_form()
        else:
            msg.showerror("Save Error", message)


    def edit_click(self):
        book_controller = BookController()
        status, message = book_controller.edit(
            self.book_id.get(),
            self.title.get(),
            self.author.get(),
            self.isbn.get(),
            self.published_year.get(),
            self.available.get()
        )
        if status:
            msg.showinfo("Edit", message)
            self.reset_form()
        else:
            msg.showerror("Edit Error", message)

    def delete_click(self):
        book_controller = BookController()
        status, message = book_controller.delete(
            self.book_id.get()
        )
        if status:
            msg.showinfo("Remove", message)
            self.reset_form()
        else:
            msg.showerror("Remove Error", message)


    def select_book(self, event):
        item = self.table.focus()
        if item:
            values = self.table.item(item)["values"]
            self.book_id.set(values[0])
            self.title.set(values[1])
            self.author.set(values[2])
            self.isbn.set(values[3])
            self.published_year.set(values[4])
            self.available.set(values[5] == "Yes")

    def reset_form(self):
        self.book_id.set(0)
        self.title.set("")
        self.author.set("")
        self.isbn.set("")
        self.published_year.set(0)
        self.available.set(True)

        book_controller = BookController()
        status,books = book_controller.get_all_books()
        self.show_data_on_table(status, books)

    def show_available_books(self):
        book_controller = BookController()
        status, books = book_controller.get_available_books()
        self.show_data_on_table(status, books)

    def show_data_on_table(self, status, books):
        if status:
            self.table.delete(*self.table.get_children())
            for book in books:
                tag = "available" if book[5] == "Yes" else "not"
                self.table.insert("", END, values=book, tags=(tag,))
        else:
            msg.showerror("Error", "Failed to load books.")

    def search_by_title(self,event):
        book_controller = BookController()
        status,books = book_controller.search_books_by_title(self.search_title.get())
        self.show_data_on_table(status,books)

    def search_by_author(self,event):
        book_controller = BookController()
        status, books = book_controller.search_books_by_author(self.search_author.get())
        self.show_data_on_table(status, books)

    def search_by_isbn(self,event):
        book_controller = BookController()
        status, books= book_controller.search_books_by_isbn(self.search_isbn.get())
        self.show_data_on_table(status, books)




