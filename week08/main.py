from cafe import Order
from storage import load_menu, save_menu, append_order, load_orders, write_report


def show_menu(menu):
    for item in menu.values():
        print(item)


def create_order(menu):
    customer = input("Customer name: ").strip()

    if not customer:
        print("Customer name cannot be empty.")
        return

    old_orders = load_orders()
    order_id = len(old_orders) + 1

    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()

        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]

        if not item.can_sell(quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        order.add(item, quantity)

        print(f"Added: {quantity} x {item.name}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())

    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()

    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        item_count = sum(items.values())

        print(f"{order_id} | {customer} | {item_count} items | {total:.2f} TRY")


def create_report(menu):
    orders = load_orders()

    number_of_orders = len(orders)

    revenue = sum(order[3] for order in orders)

    if number_of_orders > 0:
        average = revenue / number_of_orders
    else:
        average = 0

    sold_items = {}
    category_sales = {
        "coffee": 0,
        "tea": 0,
        "food": 0
    }

    for order in orders:
        items = order[2]

        for code, quantity in items.items():
            sold_items[code] = sold_items.get(code, 0) + quantity

            if code in menu:
                category = menu[code].category
                category_sales[category] += quantity

    if sold_items:
        best_code = max(sold_items, key=sold_items.get)
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller = f"{best_name} ({sold_items[best_code]})"
    else:
        best_seller = "none"

    low_stock_items = []

    for item in menu.values():
        if item.stock < 5:
            low_stock_items.append(f"{item.name} ({item.stock})")

    if low_stock_items:
        low_stock = ", ".join(low_stock_items)
    else:
        low_stock = "none"

    lines = [
        f"Orders: {number_of_orders}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average:.2f} TRY",
        f"Best seller: {best_seller}",
        "Items sold by category:",
        f"  coffee: {category_sales['coffee']}",
        f"  tea: {category_sales['tea']}",
        f"  food: {category_sales['food']}",
        f"Low stock: {low_stock}"
    ]

    for line in lines:
        print(line)

    write_report(lines)

    print("Report saved to data/report.txt")


def main():

    try:
        menu = load_menu()

    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:

        command = input(
            "\nmenu / order / history / report / quit: "
        ).strip().lower()

        if command == "menu":
            show_menu(menu)

        elif command == "order":
            create_order(menu)

        elif command == "history":
            show_history()

        elif command == "report":
            create_report(menu)

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()