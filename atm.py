bal = int(input("enter your balance : "))
amount = int(input("enter a amount to withdraw : "))

min_bal = 1000
daily_limit = 20000

if (amount % 100 != 0):
    print("amount must be a multiple of 100")
elif (amount <= 0):
    print("enter valid amount")
elif (amount > daily_limit):
    print("amount exceeds")
elif (bal - amount < min_bal):
    print("minimum balance has to be 1000")
else:
    print("transaction successful ")