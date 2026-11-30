balance = int (20000)
def check_balance():
  print(f"Your Balance Is :- {balance}")

def Deposit():
  global balance # add the global balance because the initial balance 
  deposit = int(input("Enter Your Amount:-"))
  balance = balance + deposit
  print(f"Your Current Balance Is :- {balance}")

def Withdraw():
  global balance
  withdraw = int(input("Enter Your Amount:-"))
  balance = balance-withdraw
  print(f"Your Current Balance Is :- {balance}")

def atm():
 while True:
  print("1.Check Balance \n2.Deposit \n3.Withdraw \n4.Cancel ")
  Choice = int(input("Select 1 To 4:- "))
  if Choice == 1:
    check_balance()
  elif Choice == 2:
    Deposit()
  elif Choice == 3:
    Withdraw()
  elif Choice == 4:
    print("exit")
    break
  else:
    print("Wrong Choice Try Again")
atm()

# def function code