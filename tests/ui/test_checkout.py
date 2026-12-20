import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_user_can_complete_a_purchase(logged_in, page):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.add_to_cart("sauce-labs-onesie")
    logged_in.open_cart()

    cart = CartPage(page)
    expect(cart.items).to_have_count(2)
    cart.checkout()

    checkout = CheckoutPage(page)
    checkout.fill_info("Test", "User", "84601")

    # The subtotal should equal the sum of the item prices
    assert checkout.subtotal_value() == pytest.approx(sum(checkout.item_price_values()))

    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "User", "84601", "First Name is required"),
        ("Test", "", "84601", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_checkout_requires_all_fields(logged_in, page, first, last, postal, expected_error):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.open_cart()
    CartPage(page).checkout()

    checkout = CheckoutPage(page)
    checkout.fill_info(first, last, postal)
    expect(checkout.error).to_contain_text(expected_error)
