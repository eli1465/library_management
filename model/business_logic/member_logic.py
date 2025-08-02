from model.repository.member_repository import *
from model.repository.loan_repository import read_loans
from datetime import datetime

class MemberBusiness:
    # ذخیره عضو جدید
    def save(self, member):
        members = read_members()
        for m in members:
            if m.member_id == member.member_id:
                return False, "Member ID already exists."
        members.append(member)
        write_members(members)
        return True, "Member saved successfully."

    # ویرایش اطلاعات عضو
    def edit(self, member):
        members = read_members()
        for i in range(len(members)):
            if members[i].member_id == member.member_id:
                members[i] = member
                write_members(members)
                return True, "Member edited successfully."
        return False, "Member not found."

    # حذف عضو
    def delete(self, member_id):
        members = read_members()
        for m in members:
            if m.member_id == member_id:
                members.remove(m)
                write_members(members)
                return True, "Member deleted successfully."
        return False, "Member not found."

    # دریافت تمام اعضا
    def find_all(self):
        members = read_members()
        return True, [m.to_tuple() for m in members]

    # جست‌وجو بر اساس نام، نام خانوادگی و تاریخ عضویت
    def find_by_name_family_date(self, name, family, date):
        result = []
        for m in read_members():
            if (name.lower() in m.name.lower() and
                family.lower() in m.family.lower() and
                date in m.membership_date):
                result.append(m.to_tuple())
        return True, result

    # بررسی محدودیت امانت
    def has_borrowed_limit(self, member_id):
        count = 0
        for loan in read_loans():
            if loan.member_id == member_id and not loan.returned:
                count += 1
        return count >= 3

    # غیرفعال کردن اعضای غیر فعال بیش از یک سال
    def deactivate_inactive_members(self):
        members = read_members()
        today = datetime.today()
        updated = []
        for m in members:
            try:
                join_date = datetime.strptime(m.membership_date, "%Y-%m-%d")
                if (today - join_date).days > 365:
                    m.is_active = False
            except:
                pass
            updated.append(m)
        write_members(updated)
        return True, "Inactive members deactivated."