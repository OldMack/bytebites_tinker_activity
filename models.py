# ByteBites Models
# Classes: Customer, MenuItem, Menu, Order

class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []  # list of past Orders

    def add_to_history(self, order):
        self.purchase_history.append(order)


class MenuItem:
    def __init__(self, name, price, category, popularity):
        self.name = name
        self.price = price              # float
        self.category = category        # e.g. "Drinks", "Desserts"
        self.popularity = popularity    # float 0.0–5.0


class Menu:
    def __init__(self):
        self.items = []  # list of MenuItems

    def add_item(self, item):
        self.items.append(item)

    def filter_by_category(self, category):
        return [item for item in self.items if item.category == category]

    def sort_by_popularity(self):
        return sorted(self.items, key=lambda x: x.popularity, reverse=True)


class Order:
    def __init__(self):
        self.items = []  # list of MenuItems

    def add_item(self, item):
        self.items.append(item)

    def calculate_total(self):
        return sum(item.price for item in self.items)
