a = int(input("enter your first value"))
b = int(input("enter your second value"))

print ("1.adddition")
print ("2.subtraction")
print ("3.division")
print ("4.multiplication")

choice = int(input("selected an operation"))

if choice ==1:
    print("you selected addition")
    print(a+b)

elif choice == 2:
    print("you selected subtraction")
    print(a-b)

elif choice == 3:
    print("you selected division")
    print(a/b)

elif choice == 4:
    print("you selected multiplication")
    print(a*b)

else:
    print("please select from the given option")