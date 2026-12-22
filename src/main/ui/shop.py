from decimal import Decimal

from playwright.sync_api import expect

from src.main.ui.login import CATALOG_URL, LOGIN_URL, submit_login


def open_catalog(page):
    page.goto(LOGIN_URL)
    submit_login(page, 'standard_user')
    expect(page).to_have_url(CATALOG_URL)
    expect(page.get_by_text('Products', exact=True)).to_be_visible()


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