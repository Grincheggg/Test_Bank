import allure
from playwright.sync_api import Locator, expect

from src.main.ui.pages.basket_page import BasketPage
from src.main.ui.pages.catalog_page import CatalogPage

class CatalogSteps:
    def __init__(self, catalog: CatalogPage) -> None:
        self.catalog = catalog

    @allure.step('Добавить товар {name}  в корзину')
    def add_product(self, name:str) -> None:
        self.catalog.add_to_cart(name)
        expect(self.catalog.remove_button(name)).to_be_visible()

    @allure.step('Убрать {name} из корзины на странице каталога')
    def remove_product(self, name:str) -> None:
        self.catalog.remove_from_cart(name)
        expect(self.catalog.add_button(name)).to_be_visible()

    def sort_and_expect(self, option:str, values: Locator, expected: list[str]) -> None:
        with allure.step(f'Выбрать сортировку {option} и проверить порядок товаров'):
            self.catalog.sort_by(option)
            expect(values).to_have_text(expected)

    @allure.step('Добавить выбранные товары и открыть корзину')
    def open_basket_with(self,names:list[str]) -> BasketPage:
        for name in names:
            self.add_product(name)
        return self.catalog.open_cart()