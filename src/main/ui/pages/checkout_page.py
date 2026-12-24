from playwright.sync_api import Page


class CheckoutPage(Page):
    def __init__(self, page: Page) -> None:
        self.title = page.locator('[data-test="title"]')
        self.items = page.locator('[data-test="inventory-item"]')
        self.first_name = page.get_by_placeholder('First Name', exact=True)
        self.last_name = page.get_by_placeholder('Last Name', exact=True)
        self.postal_code = page.get_by_placeholder('Zip/Postal Code', exact=True)
        self.continue_button = page.get_by_role('button', name='Continue', exact=True)
        self.finish_button = page.get_by_role('button', name='Finish', exact=True)
        self.error = page.locator('[data-test="error"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')
        self.confirmation = page.locator('[data-test="complete-header"]')

    def submit_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()

    def finish(self) -> None:
        self.finish_button.click()

