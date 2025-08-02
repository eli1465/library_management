from model.business_logic.member_logic import MemberBusiness
from model.entity.member import Member

class MemberController:
    def __init__(self):
        self.logic = MemberBusiness()

    def save(self, member_id, name, family, email, membership_date, is_active):
        try:
            member = Member(member_id, name, family, email, membership_date, is_active)
            return self.logic.save(member)
        except Exception as e:
            return False, str(e)

    def edit(self, member_id, name, family, email, membership_date, is_active):
        try:
            member = Member(member_id, name, family, email, membership_date, is_active)
            return self.logic.edit(member)
        except Exception as e:
            return False, str(e)

    def delete(self, member_id):
        return self.logic.delete(member_id)

    def find_all(self):
        return self.logic.find_all()

    def find_by_name_family_date(self, name, family, date):
        return self.logic.find_by_name_family_date(name, family, date)

    def has_borrowed_limit(self, member_id):
        return self.logic.has_borrowed_limit(member_id)

    def deactivate_inactive_members(self):
        return self.logic.deactivate_inactive_members()

