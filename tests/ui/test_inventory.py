import pytest
from playwright.sync_api import expect

from data import PASSWORD
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


def test_inventory_shows_six_products(logged_in):
    expect(logged_in.items).to_have_count(6)


@pytest.mark.parametrize(
    "option, key, reverse",
    [
        ("lohi", "price", False),
        ("hilo", "price", True),
        ("az", "name", False),
        ("za", "name", True),
    ],
    ids=["price-low-high", "price-high-low", "name-a-z", "name-z-a"],
)
def test_sorting_orders_products_correctly(logged_in, option, key, reverse):
    logged_in.sort_by(option)
    values = logged_in.price_values() if key == "price" else logged_in.name_values()
    assert values == sorted(values, reverse=reverse)


def test_cart_badge_tracks_add_and_remove(logged_in):
    logged_in.add_to_cart("sauce-labs-backpack")
    logged_in.add_to_cart("sauce-labs-bike-light")
    expect(logged_in.cart_badge).to_have_text("2")

    logged_in.remove_from_cart("sauce-labs-backpack")
    expect(logged_in.cart_badge).to_have_text("1")

    logged_in.remove_from_cart("sauce-labs-bike-light")
    expect(logged_in.cart_badge).to_be_hidden()


def test_each_product_has_its_own_image_standard_user(logged_in):
    sources = logged_in.image_sources()
    assert len(set(sources)) == len(sources)


@pytest.mark.xfail(reason="Known defect: problem_user sees the same image for every product", strict=True)
def test_each_product_has_its_own_image_problem_user(login_page, page):
    """SauceDemo's problem_user has bugs on purpose. This test documents one of them."""
    login_page.login("problem_user", PASSWORD)
    inventory = InventoryPage(page)
    inventory.should_be_open()                   # wait for the product page
    expect(inventory.images).to_have_count(6)    # make sure the images are there
    sources = inventory.image_sources()
    assert len(set(sources)) == len(sources)