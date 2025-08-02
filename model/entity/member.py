from model.tools.member_validation import *

class Member:
    def __init__(self, member_id, name, family, email, membership_date, active):
        self.member_id = member_id
        self.name = name
        self.family = family
        self.email = email
        self.membership_date = membership_date
        self.active = active

    @property
    def member_id(self):
        return self._member_id

    @member_id.setter
    def member_id(self, value):
        if is_valid_id(value):
            self._member_id = value
        else:
            raise ValueError("member_id must be an positive integer")

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if is_valid_name(value):
            self._name = value
        else:
            raise ValueError("name must be a non-empty string")

    @property
    def family(self):
        return self._family

    @family.setter
    def family(self, value):
        if is_valid_family(value):
            self._family = value
        else:
            raise ValueError("Family must be a non-empty string")

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if is_valid_email(value):
            self._email = value
        else:
            raise ValueError("Email Invalid")

    @property
    def membership_date(self):
        return self._membership_date

    @membership_date.setter
    def membership_date(self, value):
        if is_valid_membership_date(value):
            self._membership_date = value
        else:
            raise ValueError("membership_date must be in yyyy-mm-dd format")

    @property
    def active(self):
        return self._active

    @active.setter
    def active(self, value):
        if is_valid_active(value):
            self._active = value
        else:
            raise ValueError("is_active must be a boolean")

    def __str__(self):
        return f"{self.name} {self.family} ({self.email})"

    def __repr__(self):
        return f"Member({self.member_id}, '{self.name}', '{self.family}')"

    def to_tuple(self):
        return (
            self.member_id,
            self.name,
            self.family,
            self.email,
            self.membership_date,
            self.active
        )