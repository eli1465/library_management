from tkinter import *
from tkinter import ttk, messagebox as msg
from controller.loan_controller import LoanController

class LoanView:
    def __init__(self):
        self.win = Tk()
        self.win.title("Loan Manager")
        self.win.geometry("1150x600")

        Label(self.win, text="Loan ID").place(x=20, y=20)
        self.loan_id = IntVar()
        Entry(self.win, textvariable=self.loan_id, width=23).place(x=120, y=20)

        Label(self.win, text="Book ID").place(x=20, y=70)
        self.book_id = IntVar()
        Entry(self.win, textvariable=self.book_id, width=23).place(x=120, y=70)

        Label(self.win, text="Member ID").place(x=20, y=120)
        self.member_id = IntVar()
        Entry(self.win, textvariable=self.member_id, width=23).place(x=120, y=120)

        Label(self.win, text="Loan Date (YYYY-MM-DD)").place(x=20, y=170)
        self.loan_date = StringVar()
        Entry(self.win, textvariable=self.loan_date, width=23).place(x=195, y=170)

        Label(self.win, text="Return Date (YYYY-MM-DD)").place(x=20, y=220)
        self.return_date = StringVar()
        Entry(self.win, textvariable=self.return_date, width=23).place(x=195, y=220)

        Label(self.win, text="Returned").place(x=20, y=270)
        self.returned = BooleanVar()
        Checkbutton(self.win, variable=self.returned).place(x=120, y=270)

        Button(self.win, text="Save", command=self.save_click, width=10, height=2).place(x=20, y=350)
        Button(self.win, text="Edit", command=self.edit_click, width=10, height=2).place(x=120, y=350)
        Button(self.win, text="Delete", command=self.delete_click, width=10, height=2).place(x=220, y=350)
        Button(self.win, text="Reset", command=self.reset_form, width=10, height=2).place(x=320, y=350)

        Label(self.win, text="Search by Loan ID").place(x=450, y=20)
        self.search_loan_id = StringVar()
        self.search_loan_id_text = Entry(self.win, textvariable=self.search_loan_id, width=23)
        self.search_loan_id_text.bind("<KeyRelease>", self.search_by_loan_id)
        self.search_loan_id_text.place(x=600, y=20)

        Label(self.win, text="Search by Book ID").place(x=450, y=60)
        self.search_book_id = StringVar()
        self.search_book_id_text = Entry(self.win, textvariable=self.search_book_id, width=23)
        self.search_book_id_text.bind("<KeyRelease>", self.search_by_book_id)
        self.search_book_id_text.place(x=600, y=60)

        Label(self.win, text="Search by Member ID").place(x=450, y=100)
        self.search_member_id = StringVar()
        self.search_member_id_text = Entry(self.win, textvariable=self.search_member_id, width=23)
        self.search_member_id_text.bind("<KeyRelease>", self.search_by_member_id)
        self.search_member_id_text.place(x=600, y=100)

        Label(self.win, text="Search by Loan Date").place(x=450, y=140)
        self.search_loan_date = StringVar()
        self.search_loan_date_text = Entry(self.win, textvariable=self.search_loan_date, width=23)
        self.search_loan_date_text.bind("<KeyRelease>", self.search_by_loan_date)
        self.search_loan_date_text.place(x=600, y=140)

        # Table
        self.table = ttk.Treeview(self.win, columns=[1,2,3,4,5,6], show="headings")
        self.table.heading(1, text="Loan ID")
        self.table.heading(2, text="Book ID")
        self.table.heading(3, text="Member ID")
        self.table.heading(4, text="Loan Date")
        self.table.heading(5, text="Return Date")
        self.table.heading(6, text="Returned")

        self.table.column(1, width=70)
        self.table.column(2, width=100)
        self.table.column(3, width=100)
        self.table.column(4, width=120)
        self.table.column(5, width=120)
        self.table.column(6, width=100)

        self.table.tag_configure("returned", background="light green")
        self.table.tag_configure("not", background="pink")
        self.table.bind("<ButtonRelease>", self.select_loan)
        self.table.place(x=450, y=200, height=350)

        self.reset_form()
        self.win.mainloop()

    def save_click(self):
        loan_controller = LoanController()
        status, message = loan_controller.save(
            self.loan_id.get(),
            self.book_id.get(),
            self.member_id.get(),
            self.loan_date.get(),
            self.return_date.get(),
            self.returned.get()
        )
        if status:
            msg.showinfo("Save", message)
            self.reset_form()
        else:
            msg.showerror("Save Error", message)

    def edit_click(self):
        loan_controller = LoanController()
        status, message = loan_controller.edit(
                self.loan_id.get(),
                self.book_id.get(),
                self.member_id.get(),
                self.loan_date.get(),
                self.return_date.get(),
                self.returned.get()
        )
        if status:
            msg.showinfo("Edit", message)
            self.reset_form()
        else:
            msg.showerror("Edit Error", message)


    def delete_click(self):
        loan_controller = LoanController()
        status, message = loan_controller.delete(
            self.loan_id.get()
        )
        if status:
            msg.showinfo("Delete", message)
            self.reset_form()
        else:
            msg.showerror("Delete Error", message)

    def select_loan(self, event):
        item = self.table.focus()
        if item:
            values = self.table.item(item)["values"]
            self.loan_id.set(values[0])
            self.book_id.set(values[1])
            self.member_id.set(values[2])
            self.loan_date.set(values[3])
            self.return_date.set(values[4])
            self.returned.set(values[5] == "Yes")

    def reset_form(self):
        self.loan_id.set(0)
        self.book_id.set(0)
        self.member_id.set(0)
        self.loan_date.set("")
        self.return_date.set("")
        self.returned.set(True)

        loan_controller = LoanController()
        status,loans =loan_controller.get_all_loans()
        self.show_data_on_table(status,loans)

    def search_all(self, event):
        loan_controller = LoanController()
        loans = loan_controller.get_all_loans()
        result = []

    def show_data_on_table(self, status, loans):
        if status:
            self.table.delete(*self.table.get_children())
            for loan in loans:
                tag = "returned" if loan[5] else "not"
                self.table.insert("", END, values=loan, tags=(tag,))
        else:
            msg.showerror("Error", "Failed to load loans.")

    def search_by_loan_id(self, event):
        controller = LoanController()
        status, result = controller.search_by_loan_id(self.search_loan_id.get())
        self.show_data_on_table(status, result)

    def search_by_book_id(self, event):
        controller = LoanController()
        status, result = controller.search_by_book_id(self.search_book_id.get())
        self.show_data_on_table(status, result)

    def search_by_member_id(self, event):
        controller = LoanController()
        status, result = controller.search_by_member_id(self.search_member_id.get())
        self.show_data_on_table(status, result)

    def search_by_loan_date(self, event):
        controller = LoanController()
        status, result = controller.search_by_loan_date(self.search_loan_date.get())
        self.show_data_on_table(status, result)