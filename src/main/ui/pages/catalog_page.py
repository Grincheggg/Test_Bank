from playwright.sync_api import Page, Locator, expect

from src.main.ui.pages.basket_page import BasketPage


class CatalogPage(Page):
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self,page:Page)->None:
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cards = page.locator('[data-test="inventory-item"]:visible')
        self.names = page.locator('[data-test="inventory-item-name"]')
        self.prices = page.locator('[data-test="inventory-item-price"]')
        self.badge = page.locator('[data-test="shopping-cart-badge"]')
        self.sort_menu = page.locator('[data-test="product-sort-container"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

    def card(self, name:str) -> Locator:
        title = self.page.get_by_text(name, exact=True)
        return self.cards.filter(has=title)

    def add_button(self, name:str) -> Locator:
        return self.card(name).get_by_role('button', name='Add to cart', exact=True)

    def remove_button(self, name:str) -> Locator:
        return self.card(name).get_by_role('button', name='Remove', exact=True)

    def add_to_cart(self, name:str) -> None:
        self.add_button(name).click()

    def remove_from_cart(self, name:str) -> None:
        self.remove_button(name).click()

    def sort_by(self, option: str):
        self.sort_menu.select_option(option)

    def open_cart(self) -> BasketPage:
        self.cart_link.click()
        basket = BasketPage(self.page)
        expect(basket.title).to_have_text('Your Cart')
        expect(basket.title).to_be_visible()
        return basket

    def logout(self) -> None:
        self.page.get_by_role('button', name='Open Menu', exact=True).click()
        self.page.get_by_role('button', name='Logout', exact=True).click()
