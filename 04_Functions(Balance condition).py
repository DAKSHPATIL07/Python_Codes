# Balance Condition
Balance = 8000
Total_Balance = 10000
negative_balance = Total_Balance - Balance
if Balance < 0:
    print("Your balance is negative. Please deposit funds to avoid penalties.") 

if negative_balance < 0: 
    print("Your balance is below the minimum required balance. Please deposit funds to avoid penalties.")

withdraw = int(input("Enter the amount to withdraw: "))
if withdraw > Balance:
    print("Insufficient balance. Your current balance is:", Balance)
else:
    print("Withdrawal successful. Your updated balance is:", Balance - withdraw)
