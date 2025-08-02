from model.repository.loan_repository import *
from model.entity.loan import Loan
from datetime import datetime

class LoanBusiness:
    def save(self, loan_id, book_id, member_id, loan_date, return_date, returned):
        loans = read_loans()
        for loan in loans:
            if loan.loan_id == loan_id:
                return False, "Loan ID already exists."
        try:
            new_loan = Loan(loan_id, book_id, member_id, loan_date, return_date, returned)
            loans.append(new_loan)
            write_loans(loans)
            return True, "Loan saved successfully."
        except Exception as e:
            return False, str(e)

    def edit(self, loan_id, book_id, member_id, loan_date, return_date, returned):
        loans = read_loans()
        for i in range(len(loans)):
            if loans[i].loan_id == loan_id:
                try:
                    loans[i] = Loan(loan_id, book_id, member_id, loan_date, return_date, returned)
                    write_loans(loans)
                    return True, "Loan edited successfully."
                except Exception as e:
                    return False, str(e)
        return False, "Loan not found."

    def delete(self, loan_id):
        loans = read_loans()
        for loan in loans:
            if loan.loan_id == loan_id:
                loans.remove(loan)
                write_loans(loans)
                return True, "Loan deleted successfully."
        return False, "Loan not found."

    def get_all(self):
        return [loan.to_tuple() for loan in read_loans()]

    def is_book_already_loaned(self, book_id):
        for loan in read_loans():
            if loan.book_id == book_id and not loan.returned:
                return True
        return False

    def calculate_delay_days(self, loan_date_str, return_date_str):
        try:
            loan_date = datetime.strptime(loan_date_str, "%Y-%m-%d")
            return_date = datetime.strptime(return_date_str, "%Y-%m-%d")
            diff = (return_date - loan_date).days
            return diff if diff > 14 else 0
        except:
            return -1

    def search_by_loan_id(self, loan_id):
        result = [l.to_tuple() for l in read_loans() if str(loan_id) in str(l.loan_id)]
        return True, result

    def search_by_book_id(self, book_id):
        result = [l.to_tuple() for l in read_loans() if str(book_id) in str(l.book_id)]
        return True, result

    def search_by_member_id(self, member_id):
        result = [l.to_tuple() for l in read_loans() if str(member_id) in str(l.member_id)]
        return True, result

    def search_by_loan_date(self, loan_date):
        result = [l.to_tuple() for l in read_loans() if loan_date in l.loan_date]
        return True, result