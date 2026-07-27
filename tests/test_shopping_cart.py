import pytest
from shopping_cart import ShoppingCart

@pytest.fixture
def cart():
    return ShoppingCart()

@pytest.mark.parametrize(
    "item, quantity, expected_exception",
    [
        ("apple", "five", TypeError),
        ("apple", -2, ValueError),
        ("apple", 0, ValueError),
    ]
)
def test_add_invalid_quantities(cart, item, quantity, expected_exception):
    with pytest.raises(expected_exception):
        cart.add_item(item, quantity)