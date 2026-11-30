# 1) Finding Greatest number from 3 numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if (a >= b) and (a >= c):
    greatest = a
elif (b >= a) and (b >= c):
    greatest = b
else:
    greatest = c
print("The greatest number is:", greatest)


# 2) Farenheit to Celsius code
farenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (farenheit - 32) * 5 / 9
print(f"{farenheit}°F is equal to {celsius:.2f}°C")


# 3) Word and vowels in word count
word = input("Enter a word: ")
vowels = "aeiouAEIOU"
vowel_count = 0
for char in word:
    if char in vowels:
        vowel_count += 1
print(f"The word '{word}' contains {vowel_count} vowels.")

# 4) Make Vowels in list which was word in sentence
word = "Daksh is a smart boy"
vowels = "aeiouAEIOU"
count = 0
vowel_list = []
for char in word:
    if char in vowels:
        count += 1
        vowel_list.append(char)
print(f"The word '{word}' contains {count} vowels: {vowel_list}")
print("The vowels in the word are:", vowel_list)

# 5) No Repeted Vowels in list which was word in sentence
word = "Daksh is a smart boy"
vowels = "aeiouAEIOU"
vowel_set = set()
for char in word:
    if char in vowels:
        vowel_set.add(char)
print(f"The word '{word}' contains {len(vowel_set)} unique vowels: {vowel_set}")

# 6) Taking a number which is divisible by 5 in list
number_list = [34,45,90,55,23,10,15,20]
for number in number_list:
    if number % 5 == 0:
        print(f"{number} is divisible by 5.")
    else:
        print(f"{number} is not divisible by 5.")

  # 7) Print unique elements from list
unique_list = [12, 34, 12, 45, 67, 34, 89]
unique_elements = list(set(unique_list))
print(f"Unique elements in the list are: {unique_elements}")

# 8) Print Leap year or not in program
leap_year = int(input("Enter a year:"))
if(leap_year % 4 == 0 and (leap_year % 100 != 0 or leap_year % 400 == 0)):
    print(f"{leap_year} is a leap year.")
else:
    print(f"{leap_year} is not a leap year.")

