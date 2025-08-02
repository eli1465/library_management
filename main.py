from view.book_view import BookView
from view.member_view import MemberView
from view.loan_view import LoanView

if __name__ == "__main__":
    print("Select interface:")
    print("1. Book ManagerGUI")
    print("2. Member ManagerGUI")
    print("3. Loan ManagerGUI")
    choice = input("Enter your choice please (1/2/3): ")

    if choice == "1":
        BookView()
    elif choice == "2":
        MemberView()
    elif choice == "3":
        LoanView()
    else:
        print("Invalid choice.")