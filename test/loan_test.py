from model.entity.loan import Loan

# Test 1: Create loan
loan = Loan(1, 101, 201, "2024-07-01", "2024-07-15", False)
print("Test 1: loan created:", loan)

# Test 2: Add to list
loans = []
loans.append(loan)
print("Test 2: loan added to list:", loans)

# Test 3: Check loan_id
print("Test 3: loan_id is", loan.loan_id)

# Test 4: Change return status
loan.returned = True
print("Test 4: returned is", loan.returned)

# Test 5: Invalid loan_id
try:
    loan.loan_id = -1
except Exception as e:
    print("Test 5: invalid loan_id:", e)

# Test 6: Invalid loan_date
try:
    loan.loan_date = "07-01-2024"
except Exception as e:
    print("Test 6: invalid loan_date:", e)

# Test 7: Convert to tuple
print("Test 7: loan tuple:", loan.to_tuple())