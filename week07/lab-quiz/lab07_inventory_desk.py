products = {
    "P001": {"name": "Laptop", "price": 25000, "stock": 10},
    "P002": {"name": "Mouse", "price": 500, "stock": 20},
    "P003": {"name": "Keyboard", "price": 1000, "stock": 15}
}


def show_stock():
    print("\n--- STOCK LIST ---")

    for code, product in products.items():
        print(code, product["name"], product["price"], product["stock"])


def sell_item():
    code = input("Enter product code: ")

    if code in products:
        quantity = int(input("Enter quantity: "))

        if quantity > 0 and quantity <= products[code]["stock"]:
            products[code]["stock"] -= quantity
            print("Sale successful!")

        else:
            print("Not enough stock or invalid quantity.")

    else:
        print("Product not found.")


def restock_item():
    code = input("Enter product code: ")

    if code in products:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            products[code]["stock"] += quantity
            print("Stock updated!")

        else:
            print("Invalid quantity.")

    else:
        print("Product not found.")


def print_report():
    print("\n--- INVENTORY REPORT ---")

    total_value = 0

    for code, product in products.items():
        value = product["price"] * product["stock"]
        total_value += value

        print(product["name"], "Stock:", product["stock"], "Value:", value)

    print("Total inventory value:", total_value)


while True:
    print("\n--- INVENTORY DESK ---")
    print("1. Show Stock")
    print("2. Sell Item")
    print("3. Restock Item")
    print("4. Print Report")
    print("5. Exit")

    choice = input("Choose a command: ")

    if choice == "1":
        show_stock()

    elif choice == "2":
        sell_item()

    elif choice == "3":
        restock_item()

    elif choice == "4":
        print_report()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")