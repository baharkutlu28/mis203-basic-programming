CATEGORIES = ("coffee", "tea", "food")


class MenuItem:

    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock -= quantity
            return True
        return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code:<5} {self.name:<15} {self.category:<8} {self.price:>7.2f} TRY   stock: {self.stock}"


class Order:

    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = item.price * quantity
            self.lines.append((item.code, item.name, quantity, line_total))
            return True
        return False

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        items = []

        for line in self.lines:
            items.append(f"{line[0]}:{line[2]}")

        items_text = ",".join(items)

        return f"{self.order_id}|{self.customer}|{items_text}|{self.total():.2f}"

    def receipt(self):
        result = f"--- Order {self.order_id}: {self.customer} ---\n"

        for line in self.lines:
            result += f"{line[2]} x {line[1]:<15} {line[3]:.2f} TRY\n"

        result += f"Subtotal: {self.subtotal():.2f} TRY\n"
        result += f"Discount: {self.discount():.2f} TRY\n"
        result += f"Total: {self.total():.2f} TRY"

        return result