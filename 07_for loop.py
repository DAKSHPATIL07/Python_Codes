# Question 1: Print numbers from 1 to 10.
for i in range(1, 11):
    print(i)


# Question 2: Print numbers up to n.
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(i)


# Question 3: Print even numbers up to n.
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)


# Question 4: Print odd numbers up to n.
n = int(input("Enter a number: "))

for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)


# Question 5: Find the sum of numbers from 1 to 10.
total = 0

for i in range(1, 11):
    total = total + i

print("Total:", total)


# Question 6: Print the multiplication table of n.
n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# Question 7: Find the factorial of n.
n = int(input("Enter a number: "))
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial:", fact)


# Question 8: Find the sum of even numbers up to n.
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        total = total + i

print("Sum of even numbers:", total)


# Question 9: Count numbers divisible by 5.
n = int(input("Enter a number: "))
count = 0

for i in range(1, n + 1):
    if i % 5 == 0:
        count = count + 1

print("Count:", count)


# Question 10: Reverse a number.
n = int(input("Enter a number: "))
rev = 0

for i in range(len(str(n))):
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print("Reverse:", rev)


# Question 11: Find the sum of digits.
n = int(input("Enter a number: "))
total = 0

for i in range(len(str(n))):
    digit = n % 10
    total = total + digit
    n = n // 10

print("Sum of digits:", total)


# Question 12: Check whether a number is prime.
n = int(input("Enter a number: "))
count = 0

for i in range(1, n + 1):
    if n % i == 0:
        count = count + 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime Number")

    