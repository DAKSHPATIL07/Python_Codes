
import json  # Import JSON module

# Q1. Create a dictionary containing food ratings
food_ratings = {
    "organic dog food": 2,
    "human food": 10
}

# Serialization: Convert Python dictionary into JSON string
json_data = json.dumps(food_ratings)

print("Food Ratings JSON:")
print(json_data)


# Q2. Create a person dictionary
person = {
    "name": "Priya",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 8,

    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },

    "friends": [
        {
            "name": "Neha",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "Sneha",
            "hobbies": ["running", "swimming"]
        }
    ]
}

# Q3. Write person dictionary data into a JSON file

with open("hello_person.json", mode="w", encoding="utf-8") as write_file:
    json.dump(person, write_file, indent=4)
    # Serialization: Convert Python dictionary into JSON format and save it

print("\nPerson data saved successfully!")


# Q4. Read data from the JSON file

with open("hello_person.json", mode="r", encoding="utf-8") as read_file:
    person_data = json.load(read_file)
    # Deserialization: Convert JSON file data into Python dictionary

print("\nPerson Details:")
print(person_data)


# Q5. Convert JSON string back into Python dictionary

python_data = json.loads(json_data)
# Deserialization: Convert JSON string into Python dictionary

print("\nFood Ratings Python Dictionary:")
print(python_data)







