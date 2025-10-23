initial_balance = float(input("Enter initial balance: ₹"))
deposit_amount = float(input("Enter deposit amount: ₹"))
new_balance = initial_balance + deposit_amount
print(f"Initial Balance: ₹{initial_balance:.0f}")
print(f"Deposit: ₹{deposit_amount:.0f}")
print(f"New Balance after deposit: ₹{new_balance:.0f}")
withdraw_amount = float(input("Enter withdraw amount: ₹"))
final_balance = new_balance - withdraw_amount
print(f"Withdraw: ₹{withdraw_amount:.0f}")
print(f"Final Balance: ₹{final_balance:.0f}")