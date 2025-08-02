from model.business_logic.loan_logic import LoanBusiness

class LoanController:
    def __init__(self):
        self.logic = LoanBusiness()

    def save(self, loan_id, book_id, member_id, loan_date, return_date, returned):
        return self.logic.save(loan_id, book_id, member_id, loan_date, return_date, returned)

    def edit(self, loan_id, book_id, member_id, loan_date, return_date, returned):
        return self.logic.edit(loan_id, book_id, member_id, loan_date, return_date, returned)

    def delete(self, loan_id):
        return self.logic.delete(loan_id)

    def get_all_loans(self):
        return True,self.logic.get_all()

    def is_book_already_loaned(self, book_id):
        return self.logic.is_book_already_loaned(book_id)

    def calculate_delay_days(self, loan_date, return_date):
        return self.logic.calculate_delay_days(loan_date, return_date)

    def search_by_loan_id(self,loan_id):
        return self.logic.search_by_loan_id(loan_id)

    def search_by_book_id(self, book_id):
        return self.logic.search_by_book_id(book_id)

    def search_by_member_id(self, member_id):
        return self.logic.search_by_member_id(member_id)

    def search_by_loan_date(self, loan_date):
        return self.logic.search_by_loan_date(loan_date)