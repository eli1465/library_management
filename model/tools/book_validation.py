import re

def is_valid_id(value):
    return type(value) == int and value > 0

def is_valid_title(value):
    return type(value) == str and 3 <= len(value) <= 30 and re.match(r"^[a-zA-Z ]+$", value) is not None

def is_valid_author(value):
    return type(value) == str and 3 <= len(value) <= 30 and re.match(r"^[a-zA-Z ]+$", value) is not None

def is_valid_isbn(value):
    return type(value) == str and re.match(r"^\d{10}$|^\d{13}$", value) is not None

def is_valid_year(value):
    return type(value) == int and 1000 <= value <= 2100

def is_valid_available(value):
    return type(value) == bool