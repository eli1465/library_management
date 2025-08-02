# Member Test

from model.entity.member import Member

# Test 1: Create member
m = Member(1, "John", "Smith", "john@yahoo.com", "2024-01-01", True)
print("Test 1: member created:", m)

# Test 2: Check name
print("Test 2: name is", m.name)

# Test 3: Change family
m.family = "Brown"
print("Test 3: new family is", m.family)

# Test 4: Convert to tuple
print("Test 4: member tuple:", m.to_tuple())

# Test 5: Invalid email
try:
    m.email = "johnyahoo.com"
except Exception as e:
    print("Test 5: invalid email error:", e)

# Test 6: Invalid active
try:
    m.active = "True"
except Exception as e:
    print("Test 6: invalid active error:", e)

# Test 7: Invalid membership_date
try:
    m.membership_date = "1400"
except Exception as e:
    print("Test 7: invalid date error:", e)