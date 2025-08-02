from model.tools.loan_validation import *

class Loan:
    def __init__(self, loan_id, book_id, member_id, loan_date, return_date, returned):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.loan_date = loan_date
        self.return_date = return_date
        self.returned = returned

    @property
    def loan_id(self):
        return self._loan_id

    @loan_id.setter
    def loan_id(self, value):
        if is_valid_id(value):
            self._loan_id = value
        else:
            raise ValueError("loan_id must be a positive integer")

    @property
    def book_id(self):
        return self._book_id

    @book_id.setter
    def book_id(self, value):
        if is_valid_book_id(value):
            self._book_id = value
        else:
            raise ValueError("book_id must be a positive integer")

    @property
    def member_id(self):
        return self._member_id

    @member_id.setter
    def member_id(self, value):
        if is_valid_member_id(value):
            self._member_id = value
        else:
            raise ValueError("member_id must be a positive integer")

    @property
    def loan_date(self):
        return self._loan_date

    @loan_date.setter
    def loan_date(self, value):
        if is_valid_date(value):
            self._loan_date = value
        else:
            raise ValueError("loan_date must be in yyyy-mm-dd format")

    @property
    def return_date(self):
        return self._return_date

    @return_date.setter
    def return_date(self, value):
        if is_valid_date(value):
            self._return_date = value
        else:
            raise ValueError("return_date must be in yyyy-mm-dd format")

    @property
    def returned(self):
        return self._returned

    @returned.setter
    def returned(self, value):
        if is_valid_returned(value):
            self._returned = value
        else:
            raise ValueError("returned must be a boolean")

    def __str__(self):
        return f"Loan #{self.loan_id} - Book {self.book_id} to Member {self.member_id}"

    def __repr__(self):
        return f"Loan({self.loan_id}, {self.book_id}, {self.member_id})"

    def to_tuple(self):
        return (
            self.loan_id,
            self.book_id,
            self.member_id,
            self.loan_date,
            self.return_date,
            self.returned
        )