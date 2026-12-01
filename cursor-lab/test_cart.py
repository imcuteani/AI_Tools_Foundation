import pytest

from cart import add_item, total, remove_item, count_items, clear_cart


def test_add_item():
    cart = add_item([], 'apple', 1.50)
    assert cart == [{'name': 'apple', 'price': 1.50, 'qty': 1}]


def test_add_item_rejects_negative_price():
    with pytest.raises(ValueError, match=r"price must not be negative: -1\.5"):
        add_item([], 'apple', -1.50)


def test_add_item_rejects_qty_below_one():
    with pytest.raises(ValueError, match="qty must be at least 1: 0"):
        add_item([], 'apple', 1.50, qty=0)


def test_total_single_items():
    cart = add_item([], 'apple', 1.50)
    cart = add_item(cart, 'bread', 2.00)
    assert total(cart) == 3.50


def test_remove_item():
    cart = add_item([], 'apple', 1.50)
    cart = add_item(cart, 'bread', 2.00)
    cart = remove_item(cart, 'apple')
    assert cart == [{'name': 'bread', 'price': 2.00, 'qty': 1}]


def test_clear_cart():
    cart = add_item([], 'apple', 1.50)
    cart = add_item(cart, 'bread', 2.00)
    cart = clear_cart(cart)
    assert cart == []


def test_clear_cart_already_empty():
    assert clear_cart([]) == []


def test_count_items():
    cart = add_item([], 'apple', 1.50)
    cart = add_item(cart, 'bread', 2.00)
    assert count_items(cart) == 2


def test_get_item_count():
    pass

def test_get_item_price():
    pass

def test_get_item_total():
    pass

def test_get_total():
    pass

def test_apply_discount():
    pass

    