from model.business_logic.book_logic import BookBusiness
from model.entity.book import Book

class BookController:
    def __init__(self):
        self.logic = BookBusiness()

    def save(self, book_id, title, author, isbn, published_year, available):
        try:
            book = Book(book_id, title, author, isbn, published_year, available)
            return self.logic.save(book)
        except Exception as e:
            return False, str(e)

    def edit(self, book_id, title, author, isbn, published_year, available):
        try:
            book = Book(book_id, title, author, isbn, published_year, available)
            return self.logic.edit(book)
        except Exception as e:
            return False, str(e)

    def delete(self, book_id):
        try:
            return self.logic.delete(book_id)
        except Exception as e:
            return False, str(e)

    def get_all_books(self):
        return self.logic.get_all()

    def search_books_by_title(self, title):
        return self.logic.search_by_title(title)

    def search_books_by_author(self, author):
        return self.logic.search_by_author(author)

    def search_books_by_isbn(self, isbn):
        return self.logic.search_by_isbn(isbn)

    def get_available_books(self):
        return self.logic.get_available_books()


    def search_books(self, title, author, isbn):
        return self.logic.search_books(title, author, isbn)
