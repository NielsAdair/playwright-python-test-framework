from playwright.sync_api import Page


class CheckoutPage:
    """Checkout step one (your info), step two (overview) and the confirmation."""

    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.finish_button = page.get_by_test_id("finish")
        self.error = page.get_by_test_id("error")
        self.item_prices = page.locator(".inventory_item_price")
        self.subtotal = page.locator(".summary_subtotal_label")
        self.complete_header = page.locator(".complete-header")

    def fill_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def subtotal_value(self) -> float:
        # Text looks like "Item total: $39.98"
        return float(self.subtotal.inner_text().split("$")[1])

    def item_price_values(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.item_prices.all_inner_texts()]

    def finish(self):
        self.finish_button.click()
