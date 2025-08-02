def is_valid_id(value):
    return type(value) is int and value > 0

def is_valid_book_id(value):
    return type(value) is int and value > 0

def is_valid_member_id(value):
    return type(value) is int and value > 0

def is_valid_date(value):
    return type(value) is str and len(value) == 10  # "YYYY-MM-DD"

def is_valid_returned(value):
    return type(value) is bool