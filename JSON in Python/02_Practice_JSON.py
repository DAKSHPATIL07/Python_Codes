
import json  # Import JSON module

# JSON data
json_var = '{"country": "India", "name": "Hindi", "language": "Hindi"}'

# Deserialization: Convert JSON string into Python dictionary
data = json.loads(json_var)

# Display values
print("Country:", data["country"])
print("Name:", data["name"])
print("Language:", data["language"])

