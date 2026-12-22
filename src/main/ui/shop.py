from decimal import Decimal

from playwright.sync_api import Page, expect

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.login_page import LoginPage

CATALOG_URL = CatalogPage.URL



def open_catalog(page:Page)->CatalogPage:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login('standard_user', 'secret_sauce')
    catalog = CatalogPage(page)
    expect(page).to_have_url(CatalogPage.URL)
    expect(catalog.title).to_have_text('Products')
    expect(catalog.title).to_be_visible()
    return catalog




def product_card(page, name):
    title = page.get_by_text(name, exact=True)
    card = page.locator('[data-test="inventory-item"]').filter(has=title)
    expect(card).to_have_count(1)
    return card

def add_to_cart(page,name):
    card = product_card(page, name)
    card.get_by_role('button', name='Add to cart', exact=True).click()

def open_cart(page):
    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page.get_by_text('Your Cart', exact=True)).to_be_visible()

def amount(price_text):
    return Decimal(price_text.removeprefix('$'))