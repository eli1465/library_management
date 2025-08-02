from model.tools.book_validation import *

class Book:
    def __init__(self, book_id, title, author, isbn, published_year, available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.published_year = published_year
        self.available = available

    @property
    def book_id(self):
        return self._book_id

    @book_id.setter
    def book_id(self, value):
        if is_valid_id(value):
            self._book_id = value
        else:
            raise ValueError("Book_ID must be an integer")

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if is_valid_title(value):
            self._title = value
        else:
            raise ValueError("Title must be a non-empty string")

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if is_valid_author(value):
            self._author = value
        else:
            raise ValueError("author must be a non-empty string")

    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, value):
        if is_valid_isbn(value):
            self._isbn = value
        else:
            raise ValueError("isbn must be a string of 10 or 13 digits")

    @property
    def published_year(self):
        return self._published_year

    @published_year.setter
    def published_year(self, value):
        if is_valid_year(value):
            self._published_year = value
        else:
            raise ValueError("published_year must be a valid year between 1000 and 2100")

    @property
    def available(self):
        return self._available

    @available.setter
    def available(self, value):
        if is_valid_available(value):
            self._available = value
        else:
            raise ValueError("available must be a boolean")

    def __str__(self):
        return f"{self.title} - {self.author} ({self.published_year})"

    def __repr__(self):
        return f"Book({self.book_id}, '{self.title}', '{self.author}')"

    def to_tuple(self):
        return (
            self.book_id,
            self.title,
            self.author,
            self.isbn,
            self.published_year,
            "Yes" if self.available else "No"
        )