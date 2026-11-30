balance = int (20000)
while True:
    print("1.Check Balance \n2.Deposit \n3.Withdraw \n4.Cancel ")
    Choice = int(input("Select 1 To 4: "))
    if Choice == 1:
        print(f"Your Balance Is :- {balance}")
    elif Choice == 2:
        deposite = int(input("Enter Your Amount:-"))
        balance = balance+deposite
        print(f"Your Current Balance Is :- {balance}")
    elif Choice == 3:
        withdraw =int(input("Enter Your Amount:-"))
        balance = balance - withdraw
        print(f"Your Current Balance Is :-{balance}")
    elif Choice == 4:
        print("exit")
        break
    else:
        print("Wrong Choice Try Again") 