# Language: Python
# Description: Simple ATM Withdrawal System that validates and processes withdrawals.


account_balance = 500.0

print("Welcome to the ATM!")
withdrawal_amount = float(input("Enter the amount you'd like to withdraw: "))

if withdrawal_amount <= account_balance:
    account_balance -= withdrawal_amount
    print("Withdrawal successful!")
    print("Your remaining balance is:", account_balance)
else:
    print("Insufficient funds!")