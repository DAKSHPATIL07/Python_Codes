# To acess the dictionary file

#Code 1
import dictionary as fruits
for i in fruits.fruits:
    print(i, fruits.fruits[i])

#code 2
import dictionary as fruits
print(fruits.fruits.keys())

#Code 3
import dictionary as fruits

print("All Keys:")

for key in fruits.fruits:
    print(key)

#Code 4
import dictionary as fruits

print("All Values:")


for value in fruits.fruits.values():
    print(value)


