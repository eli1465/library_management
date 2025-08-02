from controller.book_controller import BookController

c = BookController()

# 1. Save book
print(c.save(1, "Python Basics", "John Doe", "1234567890", 2020, True))
print(c.save(2, "AI Intro", "Jane Smith", "0987654321", 2022, False))

# 2. Duplicate book_id
print(c.save(1, "Duplicate Book", "Author", "1122334455", 2021, True))

# 3. Invalid isbn
print(c.save(3, "Bad ISBN", "Author", "123", 2021, True))

# 4. Edit book
print(c.edit(2, "AI Updated", "Jane Smith", "0987654321", 2022, True))

# 5. Edit not exists
print(c.edit(99, "Not Exist", "X", "1111111111", 2021, True))

# 6. Delete existing
print(c.delete(1))

# 7. Delete not exists
print(c.delete(77))

# 8. Search by title
print(c.search_books_by_title("AI"))

# 9. Search by author
print(c.search_books_by_author("Jane"))

# 10. Search by isbn
print(c.search_books_by_isbn("0987654321"))

# 11. Get all
print(c.get_all_books())

# 12. Get available only
print(c.get_available_books())