from models import Customer, MenuItem, Menu, Order

def test_calculate_total_with_multiple_items():
    order = Order()
    order.add_item(MenuItem("Burger", 10.00, "Mains", 4.5))
    order.add_item(MenuItem("Soda", 5.00, "Drinks", 3.8))
    assert order.calculate_total() == 15.00

def test_order_total_is_zero_when_empty():
    order = Order()
    assert order.calculate_total() == 0

def test_filter_by_category_returns_only_drinks():
    menu = Menu()
    menu.add_item(MenuItem("Soda", 2.99, "Drinks", 4.0))
    menu.add_item(MenuItem("Burger", 9.99, "Mains", 4.5))
    drinks = menu.filter_by_category("Drinks")
    assert len(drinks) == 1
    assert drinks[0].name == "Soda"
