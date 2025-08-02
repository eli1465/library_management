import pickle
import os

member_file = "member.dat"

def file_exists(file_name):
    return os.path.exists(file_name)

def read_members():
    if file_exists(member_file):
        file = open(member_file, "rb")
        member_list = pickle.load(file)
        file.close()
        return member_list
    else:
        return []

def write_members(member_list):
    file = open(member_file, "wb")
    pickle.dump(member_list, file)
    file.close()