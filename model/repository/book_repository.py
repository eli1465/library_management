import pickle
import os

book_file = "book.dat"

def file_exists(file_name):
    return os.path.exists(file_name)

def read_books():
    if file_exists(book_file):
        file = open(book_file, "rb")
        book_list = pickle.load(file)
        file.close()
        return book_list
    else:
        return []

def write_books(book_list):
    file = open(book_file, "wb")
    pickle.dump(book_list, file)
    file.close()