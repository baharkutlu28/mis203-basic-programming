from pathlib import Path
from cafe import MenuItem, CATEGORIES


DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu = {}

    file_path = DATA / "menu.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            parts = line.strip().split("|")

            if len(parts) != 5:
                print(f"Skipped line {line_number}: {line.strip()}")
                continue

            code, name, category, price, stock = parts

            try:
                price = float(price)
                stock = int(stock)
            except ValueError:
                print(f"Skipped line {line_number}: {line.strip()}")
                continue

            if category not in CATEGORIES:
                print(f"Skipped line {line_number}: {line.strip()}")
                continue

            code = code.upper()

            item = MenuItem(code, name, category, price, stock)

            menu[code] = item

    return menu


def save_menu(menu):
    file_path = DATA / "menu.txt"

    with open(file_path, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    file_path = DATA / "orders.txt"

    with open(file_path, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders = []

    file_path = DATA / "orders.txt"

    if not file_path.exists():
        return orders

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")

            if len(parts) != 4:
                continue

            try:
                order_id = int(parts[0])
                customer = parts[1]
                total = float(parts[3])

                items = {}

                if parts[2]:
                    for product in parts[2].split(","):
                        code, quantity = product.split(":")
                        items[code] = int(quantity)

                orders.append((order_id, customer, items, total))

            except ValueError:
                continue

    return orders


def write_report(lines):
    file_path = DATA / "report.txt"

    with open(file_path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")