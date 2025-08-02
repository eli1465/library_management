import pickle
import os

loan_file = "loan.dat"

def file_exists(file_name):
    return os.path.exists(file_name)

def read_loans():
    if file_exists(loan_file):
        file = open(loan_file, "rb")
        loan_list = pickle.load(file)
        file.close()
        return loan_list
    else:
        return []

def write_loans(loan_list):
    file = open(loan_file, "wb")
    pickle.dump(loan_list, file)
    file.close()