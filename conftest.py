"""Shared fixtures for the whole suite."""
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from data import PASSWORD


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    """SauceDemo marks elements with data-test, so get_by_test_id() should look for that."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def logged_in(login_page, page) -> InventoryPage:
    """Start a test already logged in as the standard user."""
    login_page.login("standard_user", PASSWORD)
    inventory = InventoryPage(page)
    inventory.should_be_open()
    return inventory
