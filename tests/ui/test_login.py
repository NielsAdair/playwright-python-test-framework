import pytest
from playwright.sync_api import expect

from data import PASSWORD
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_standard_user_can_log_in(login_page, page):
    login_page.login("standard_user", PASSWORD)
    InventoryPage(page).should_be_open()


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("locked_out_user", PASSWORD, "Sorry, this user has been locked out"),
        ("", PASSWORD, "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["wrong-password", "locked-out-user", "empty-username", "empty-password"],
)
def test_login_rejects_invalid_attempts(login_page, username, password, expected_error):
    login_page.login(username, password)
    login_page.should_show_error(expected_error)


def test_inventory_requires_login(page):
    """Going straight to a protected page without logging in should be blocked."""
    page.goto("/inventory.html")
    expect(page.get_by_test_id("error")).to_contain_text("only access")
