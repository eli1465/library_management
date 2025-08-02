from model.repository.book_repository import *

class BookBusiness:
    # ذخیره کتاب جدید
    def save(self, book):
        books = read_books()
        for b in books:
            if b.book_id == book.book_id:
                return False, "Book ID already exists."
        books.append(book)
        write_books(books)
        return True, "Book saved successfully."

    # ویرایش کتاب موجود
    def edit(self, book):
        books = read_books()
        for i in range(len(books)):
            if books[i].book_id == book.book_id:
                books[i] = book
                write_books(books)
                return True, "Book edited successfully."
        return False, "Book not found."

    # حذف کتاب با آی‌دی
    def delete(self, book_id):
        books = read_books()
        for book in books:
            if book.book_id == book_id:
                books.remove(book)
                write_books(books)
                return True, "Book deleted successfully."
        return False, "Book not found."

    # دریافت همه‌ی کتاب‌ها
    def get_all(self):
        books = read_books()
        return True, [b.to_tuple() for b in books]

    # جستجو بر اساس عنوان
    def search_by_title(self, title):
        books = read_books()
        result = [b.to_tuple() for b in books if title.lower() in b.title.lower()]
        return True, result

    # جستجو بر اساس نویسنده
    def search_by_author(self, author):
        books = read_books()
        result = [b.to_tuple() for b in books if author.lower() in b.author.lower()]
        return True, result

    # جستجو بر اساس ISBN
    def search_by_isbn(self, isbn):
        books = read_books()
        result = [b.to_tuple() for b in books if isbn.lower() in b.isbn.lower()]
        return True, result


    def get_available_books(self):
        books = read_books()
        result = [b.to_tuple() for b in books if b.available]
        return True, result


    # جستجو بر اساس عنوان، نویسنده و ISBN
    def search_books(self, title, author, isbn):
        result = []
        for book in read_books():
            if (title.lower() in book.title.lower() and
                author.lower() in book.author.lower() and
                isbn.lower() in book.isbn.lower()):
                result.append(book.to_tuple())
        return True, result
