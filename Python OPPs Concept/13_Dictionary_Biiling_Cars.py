# Car Billing System using Key-Value Pairs

# Dictionary stores product as key and price as value
products = {
    "Tyre": 5000,
    "Seat Cover": 2000,
    "Steering": 3000,
    "Headlight": 1500
}

total = 0  # Stores the final bill amount / Intialize total.

print("Car Billing System")

# Loop through dictionary to access key-value pairs / For Loop.
for key, value in products.items():

    # Get product quantity from the user / User Input.
    quantity = int(input("Enter quantity of " + key + ": "))

    # Calculate amount using price and quantity / Formula: amount = price * quantity
    amount = value * quantity

    # Add each product amount to the total bill
    total += amount

    # Display product billing details
    print("Product:", key)
    print("Price:", value)
    print("Quantity:", quantity)
    print("Amount:", amount)
    print("--------------------")

# Display the final bill amount
print("Total Bill:", total)





