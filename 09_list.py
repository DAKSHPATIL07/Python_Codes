# 1. Create a List and Access Using For Loop
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

for i in fruits:
    print(i)

# 2. Access List Using Index
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

for i in range(len(fruits)):
    print(fruits[i])

# 3. Access List Using Index and Value
numbers = [10, 20, 30, 40, 50]

for index, value in enumerate(numbers):
    print("Index:", index, "Value:", value)

# 4. Using Specific Fruit Name
fruits = ["Apple", "Banana", "Mango", "Orange"]

for i in fruits:
    if i == "Mango":
        print(i)

# 5. Append New Fruit to List
fruits = ["Apple", "Banana", "Mango", "Orange"]
fruits.append("Grapes")
print(fruits)

# 6. Remove Fruit from List
fruits = ["Apple", "Banana", "Mango", "Orange"]
fruits.remove("Mango")
print(fruits)

# 7. Sort List in Ascending Order
numbers = [50, 20, 10, 40, 30]
numbers.sort()
print(numbers)

# 8. Sort List in Descending Order
numbers = [50, 20, 10, 40, 30]
numbers.sort(reverse=True)
print(numbers)

# 9. change directory value of list
fruits = ["Apple", "Banana", "Mango", "Orange"]
fruits[2] = "Kiwi"
print(fruits)

