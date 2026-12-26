from decimal import Decimal

import allure
from playwright.sync_api import expect

from src.main.ui.pages.basket_page import BasketPage
from src.main.ui.shop import amount, expect_items
from src.main.ui.steps.checkout_steps import CheckoutSteps


class BasketSteps:
    def __init__(self, basket: BasketPage) -> None:
        self.basket = basket


    @allure.step('Нажать Remove у товара {name} в корзине')
    def remove_product(self, name: str) -> None:
        self.basket.remove_item(name)

    @allure.step('Проверить состав открытой корзины')
    def expect_contents(self, names: list[str])-> None:
        expect(self.basket.title).to_have_text('Your Cart')
        expect_items(self.basket.items, names)

    @allure.step('Сложить цены {count} позиций по одной штуке')
    def subtotal_for_single_units(self, count: int) -> Decimal:
        expect(self.basket.quantities).to_have_text(['1']*count)
        expect(self.basket.prices).to_have_count(count)
        labels = self.basket.prices.all_text_contents()
        return sum((amount(text) for text in labels), Decimal('0'))

    @allure.step('Откырть форму оформления из корзины')
    def start_checkout(self) -> CheckoutSteps:
        checkout = self.basket.start_checkout()
        return CheckoutSteps(checkout)


