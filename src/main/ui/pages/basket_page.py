from playwright.sync_api import Page, expect

from src.main.ui.pages.checkout_page import CheckoutPage


class BasketPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.items = page.locator('[data-test="inventory-item"]')
        self.names = page.locator('[data-test="inventory-item-name"]')
        self.prices = self.items.locator('[data-test="inventory-item-price"]')
        self.quantities = self.items.locator('[data-test="item-quantity"]')
        self.checkout_button = page.get_by_role('button', name='Checkout', exact=True)

    def remove_item(self, name: str) -> None:
        title = self.page.get_by_text(name, exact=True)
        row = self.items.filter(has=title)
        row.get_by_role('button', name='Remove', exact=True).click()

    def start_checkout(self) -> CheckoutPage:
        self.checkout_button.click()
        checkout = CheckoutPage(self.page)
        expect(checkout.title).to_have_text('Checkout: Your Information')
        expect(checkout.title).to_be_visible()
        return checkout