def add_item(cart: list[dict], name: str, price: float, qty: int = 1) -> list[dict]:
    """Add an item to the cart and return the cart.

    Args:
        cart: The cart to update.
        name: Item name.
        price: Item price. Must be zero or greater.
        qty: Quantity to add. Must be at least 1.

    Returns:
        The same cart, with the new item appended.

    Raises:
        ValueError: If price is negative or qty is less than 1.
    """
    if price < 0:
        raise ValueError(f"price must not be negative: {price}")
    if qty < 1:
        raise ValueError(f"qty must be at least 1: {qty}")
    cart.append({'name': name, 'price': price, 'qty': qty})
    return cart


def total(cart):
    """Return the sum of item prices, ignoring quantity."""
    return sum(item['price'] for item in cart)


def remove_item(items, name):
    """Remove the first item with the given name and return the cart."""
    for item in items:
        if item['name'] == name:
            items.remove(item)
            return items
    return items


def clear_cart(cart: list[dict]) -> list[dict]:
    """Remove every item from the cart and return it."""
    cart.clear()
    return cart


def count_items(items):
    """Return the sum of quantities in the cart."""
    return sum(item['qty'] for item in items)


def get_item_count(items, name):
    """Return the quantity of the named item, or 0 if it is missing."""
    for item in items:
        if item['name'] == name:
            return item['qty']
    return 0


def get_item_price(items, name):
    """Return the price of the named item, or 0 if it is missing."""
    for item in items:
        if item['name'] == name:
            return item['price']
    return 0


def get_item_total(items, name):
    """Return price times quantity for the named item, or 0 if it is missing."""
    for item in items:
        if item['name'] == name:
            return item['price'] * item['qty']
    return 0


def get_item_total(items):
    """Return the sum of price times quantity for every item."""
    return sum(item['price'] * item['qty'] for item in items)


def get_total(items):
    """Return the sum of price times quantity for every item."""
    return sum(item['price'] * item['qty'] for item in items)


def apply_discount(total, percent):
    """Return the total after subtracting a percentage discount."""
    return total * (1 - percent / 100)  # Convert percentage to decimal


def apply_tax(total, tax_rate):
    """Return the total after adding a percentage tax."""
    return total * (1 + tax_rate / 100)  # Convert percentage to decimal


def apply_shipping(total, shipping_cost):
    """Return the total after adding a flat shipping cost."""
    return total + shipping_cost


def apply_promo_code(total, promo_code):
    """Return the total minus 10 when promo_code is '10off'."""
    if promo_code == '10off':
        return total - 10

def apply_discount(total, percent):
    """Return the total after subtracting a percentage discount."""
    return total * (1 - percent / 100)  # Convert percentage to decimal

def apply_tax(total, tax_rate):
    """Return the total after adding a percentage tax."""
    return total * (1 + tax_rate / 100)  # Convert percentage to decimal

def apply_shipping(total, shipping_cost):
    """Return the total after adding a flat shipping cost."""
    return total + shipping_cost

def apply_promo_code(total, promo_code):
    """Return the total minus 10 when promo_code is '10off'."""
    if promo_code == '10off':
        return total - 10
