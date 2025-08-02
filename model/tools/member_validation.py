import re

def is_valid_id(value):
    return type(value) == int and value > 0

def is_valid_name(value):
    return type(value) == str and re.match(r"^[A-Za-z\s]{3,30}$", value) is not None

def is_valid_family(value):
    return type(value) == str and re.match(r"^[A-Za-z\s]{3,30}$", value) is not None

def is_valid_email(value):
    return type(value) == str and re.match(r"^[a-z][a-z0-9_.]{1,49}@(gmail|yahoo)\.com$", value) is not None

def is_valid_membership_date(value):
    return type(value) == str and re.match(r"^\d{4}-\d{2}-\d{2}$", value)

def is_valid_active(value):
    return type(value) == bool