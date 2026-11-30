# Q1)
'''try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter numbers only!")

else:
    print("Program executed successfully.")

finally:
    print("Program completed.")

# There are various error like index error, key error, type error, value error, zero division error, and many more.

'''

# Q2}
'''# Ecpetion Handling in Python using that Bank example (wjile loop code is used )

blance = 20000

while True:
    try:
        print("\n1.Check Blance \n2.Deposit \n3.Withdraw \n4.Cancel")

        Choice = int(input("Select 1 To 4: "))

        if Choice == 1:
            print(f"Your Blance Is :- {blance}")

        elif Choice == 2:
            deposite = int(input("Enter Your Amount:- "))

            if deposite <= 0:
                raise ValueError

            blance = blance + deposite
            print(f"Your Current Blance Is :- {blance}")

        elif Choice == 3:
            withdraw = int(input("Enter Your Amount:- "))

            if withdraw <= 0:
                raise ValueError

            if withdraw > blance:
                print("Error: Insufficient Balance!")

            else:
                blance = blance - withdraw
                print(f"Your Current Blance Is :- {blance}")

        elif Choice == 4:
            print("Thank You For Using Our Banking System!")
            break

        else:
            print("Wrong Choice! Select Between 1 To 4.")

    except ValueError:
        print("Value Error: Please Enter Valid Numbers!")

    except ZeroDivisionError:
        print("Zero Division Error: Cannot Divide By Zero!")

    except IndexError:
        print("Index Error: List Index Is Out Of Range!") '''

# Q3)

try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter a valid number!")

except NameError:
    print("Error: Name error occurred!")




