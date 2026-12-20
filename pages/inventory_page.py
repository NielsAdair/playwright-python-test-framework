import re

from playwright.sync_api import Page, expect


class InventoryPage:
    """The product list shown after login."""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.prices = page.locator(".inventory_item_price")
        self.names = page.locator(".inventory_item_name")
        self.images = page.locator(".inventory_item img")
        self.sort_dropdown = page.get_by_test_id("product-sort-container")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def should_be_open(self):
        expect(self.page).to_have_url(re.compile(r".*/inventory\.html$"))
        expect(self.title).to_have_text("Products")

    def sort_by(self, option: str):
        """option: 'az', 'za', 'lohi' or 'hilo'."""
        self.sort_dropdown.select_option(option)

    def price_values(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.prices.all_inner_texts()]

    def name_values(self) -> list[str]:
        return self.names.all_inner_texts()

    def image_sources(self) -> list[str]:
        return [img.get_attribute("src") for img in self.images.all()]

    def add_to_cart(self, product_slug: str):
        """product_slug like 'sauce-labs-backpack'."""
        self.page.get_by_test_id(f"add-to-cart-{product_slug}").click()

    def remove_from_cart(self, product_slug: str):
        self.page.get_by_test_id(f"remove-{product_slug}").click()

    def open_cart(self):
        self.cart_link.click()
