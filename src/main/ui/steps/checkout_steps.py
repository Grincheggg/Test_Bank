from decimal import Decimal

import allure
from playwright.sync_api import expect

from src.main.ui.pages.checkout_page import CheckoutPage

class CheckoutSteps:
    def __init__(self, checkout: CheckoutPage) -> None:
        self.checkout = checkout

    @allure.step('Заполнить данные покупателя и нажать Continue')
    def submit_information(self,first_name: str, last_name: str, postal_code: str) -> None:
        self.checkout.submit_information(first_name, last_name, postal_code)

    @allure.step('Сверить стоимость товаров, налог и итог заказа')
    def expect_totals(self, subtotal: Decimal, tax: Decimal) -> None:
        expect(self.checkout.subtotal).to_have_text(f'Item total: ${subtotal:.2f}')
        expect(self.checkout.tax).to_have_text(f'Tax: ${tax:.2f}')
        expect(self.checkout.total).to_have_text(f'Total: ${subtotal + tax:.2f}')

    @allure.step('Завершить заказ и проверить подтверждение')
    def finish_order(self) -> None:
        self.checkout.finish()
        expect(self.checkout.confirmation).to_have_text('Thank you for your order!')

