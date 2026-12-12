"""
build a grocery store using what you have learn in python so far 
with function nested function and pass them arount to aeachother 
"""

def fruits():
    fruit = ["apple", "banana", "kiwi", "cherry"]
    return fruit


def prices():
    price = [2.50, 2.30, 1.40, 5.50]
    return price


def cart():
    my_fruit = fruits()
    my_price = prices()

    combined = zip(my_fruit, my_price)
    print(list(combined))


def calculate_cart(price, quantity):
    shopping = price * quantity
    return shopping


# Starting total
total = 0

# Welcome
user = input("Welcome! Would you like to shop? yes or no: ")

if user.lower() == "yes":

    people = int(input("How many people are shopping today? "))

    # Loop through each customer
    for i in range(people):

        print(f"\nCustomer {i + 1}")

        # Display available fruits
        print("\nAvailable fruits and prices:")
        cart()

        # Keep shopping until the customer says no
        more_items = "yes"
        customer_total = 0

        while more_items == "yes":

            item = input("\nPlease select a fruit: ").lower()

            quantity = int(input("How many would you like? "))

            my_fruit = fruits()
            my_price = prices()

            # Find the price of the selected fruit
            for fruit, price in zip(my_fruit, my_price):

                if item == fruit:

                    shopping = calculate_cart(price, quantity)

                    shopping = round(shopping, 2)

                    customer_total += shopping

                    print(f"Your purchase costs ${shopping:.2f}")

                    break

            else:
                print("Sorry, that fruit is not available.")

            more_items = input(
                "Would you like to select another fruit? yes or no: "
            ).lower()

        print(f"Customer total: ${customer_total:.2f}")

        total += customer_total

    print(f"\nTotal shopping cost: ${total:.2f}")

else:
    print("Have a nice day! Come back soon.")

