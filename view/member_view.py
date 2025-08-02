from tkinter import *
from tkinter import ttk, messagebox as msg
from controller.member_controller import MemberController

class MemberView:
    def __init__(self):
        self.win = Tk()
        self.win.title("Member Manager")
        self.win.geometry("1250x600")

        Label(self.win, text="ID").place(x=20, y=20)
        self.member_id = IntVar()
        Entry(self.win, textvariable=self.member_id, width=23).place(x=120, y=20)

        Label(self.win, text="Name").place(x=20, y=70)
        self.name = StringVar()
        Entry(self.win, textvariable=self.name, width=23).place(x=120, y=70)

        Label(self.win, text="Family").place(x=20, y=120)
        self.family = StringVar()
        Entry(self.win, textvariable=self.family, width=23).place(x=120, y=120)

        Label(self.win, text="Email").place(x=20, y=170)
        self.email = StringVar()
        Entry(self.win, textvariable=self.email, width=23).place(x=120, y=170)

        Label(self.win, text="Membership Date").place(x=20, y=220)
        self.membership_date = StringVar()
        Entry(self.win, textvariable=self.membership_date, width=23).place(x=130, y=220)

        Label(self.win, text="Active").place(x=20, y=270)
        self.active = BooleanVar()
        Checkbutton(self.win, variable=self.active).place(x=120, y=270)

        # Buttons
        Button(self.win, text="Save", command=self.save_click, width=10, height=2).place(x=20, y=350)
        Button(self.win, text="Edit", command=self.edit_click, width=10, height=2).place(x=120, y=350)
        Button(self.win, text="Delete", command=self.delete_click, width=10, height=2).place(x=220, y=350)
        Button(self.win, text="Reset", command=self.reset_form, width=10, height=2).place(x=320, y=350)

        # Search Inputs
        Label(self.win, text="Search by Name").place(x=450, y=20)
        self.search_name = StringVar()
        self.search_name_text = Entry(self.win, textvariable=self.search_name, width=23)
        self.search_name_text.place(x=600, y=20)
        self.search_name_text.bind("<KeyRelease>", self.search_by_name)

        Label(self.win, text="Search by Family").place(x=450, y=60)
        self.search_family = StringVar()
        self.search_family_text = Entry(self.win, textvariable=self.search_family, width=23)
        self.search_family_text.place(x=600, y=60)
        self.search_family_text.bind("<KeyRelease>", self.search_by_family)

        Label(self.win, text="Search by Membership Date").place(x=450, y=100)
        self.search_date = StringVar()
        self.search_date_text = Entry(self.win, textvariable=self.search_date, width=23)
        self.search_date_text.place(x=650, y=100)
        self.search_date_text.bind("<KeyRelease>", self.search_by_date)

        # Table
        self.table = ttk.Treeview(self.win, columns=[1,2,3,4,5,6], show="headings")
        self.table.heading(1, text="ID")
        self.table.heading(2, text="Name")
        self.table.heading(3, text="Family")
        self.table.heading(4, text="Email")
        self.table.heading(5, text="Membership Date")
        self.table.heading(6, text="Active")

        self.table.column(1, width=60)
        self.table.column(2, width=150)
        self.table.column(3, width=150)
        self.table.column(4, width=180)
        self.table.column(5, width=130)
        self.table.column(6, width=80)

        self.table.tag_configure("active", background="light green")
        self.table.tag_configure("not", background="pink")
        self.table.bind("<ButtonRelease>", self.select_member)
        self.table.place(x=450, y=150, height=400)

        self.reset_form()
        self.win.mainloop()

    def save_click(self):
        member_controller = MemberController()
        status, message = member_controller.save(
            self.member_id.get(),
            self.name.get(),
            self.family.get(),
            self.email.get(),
            self.membership_date.get(),
            self.active.get()
        )
        if status:
            msg.showinfo("Save", message)
            self.reset_form()
        else:
            msg.showerror("Save Error", message)

    def edit_click(self):
        member_controller = MemberController()
        status, message = member_controller.edit(
            self.member_id.get(),
            self.name.get(),
            self.family.get(),
            self.email.get(),
            self.membership_date.get(),
            self.active.get()
        )
        if status:
            msg.showinfo("Edit", message)
            self.reset_form()
        else:
            msg.showerror("Edit Error", message)

    def delete_click(self):
        member_controller = MemberController()
        status, message = member_controller.delete(
            self.member_id.get()
        )
        if status:
            msg.showinfo("Remove", message)
            self.reset_form()
        else:
            msg.showerror("Remove Error", message)

    def select_member(self,event):
        item = self.table.focus()
        if item:
            values = self.table.item(item)["values"]
            self.member_id.set(values[0])
            self.name.set(values[1])
            self.family.set(values[2])
            self.email.set(values[3])
            self.membership_date.set(values[4])
            self.active.set(values[5] == "Yes")


    def reset_form(self):
        self.member_id.set(0)
        self.name.set("")
        self.family.set("")
        self.email.set("")
        self.membership_date.set("")
        self.active.set(True)
        member_controller = MemberController()
        status, members = member_controller.find_all()
        self.show_data_on_table(status, members)

    def show_data_on_table(self, status, members):
        if status:
            self.table.delete(*self.table.get_children())
            for m in members:
                tag = "active" if m[5]  else "not"
                self.table.insert("", END, values=m, tags=(tag,))
        else:
            msg.showerror("Error", "Failed to load members.")

    def search_by_name(self, event):
        member_controller = MemberController()
        status, result = member_controller.find_by_name_family_date(self.search_name.get(), "", "")
        self.show_data_on_table(status, result)

    def search_by_family(self, event):
        member_controller = MemberController()
        status, result = member_controller.find_by_name_family_date("", self.search_family.get(), "")
        self.show_data_on_table(status, result)

    def search_by_date(self, event):
        member_controller = MemberController()
        status, result = member_controller.find_by_name_family_date("", "", self.search_date.get())
        self.show_data_on_table(status, result)