from decimal import Decimal

import pytest
from playwright.sync_api import expect

from src.main.ui.login import CATALOG_URL, LOGIN_URL, submit_login


def open_catalog(page):
    page.goto(LOGIN_URL)
    submit_login(page, username='standard_user')
    expect(page).to_have_url(CATALOG_URL)
    expect(page.get_by_text('Products', exact=True)).to_be_visible()


def test_six_products_are_visible(page):
    open_catalog(page)
    cards = page.locator('[data-test="inventory-item"]:visible')
    expect(cards).to_have_count(6)


def test_sort_by_name(page):
    open_catalog(page)
    names = page.locator('[data-test="inventory-item-name"]')
    expect(names).to_have_count(6)
    original = names.all_text_contents()
    ascending = sorted(original)
    descending = sorted(original, reverse=True)
    assert ascending != descending

    menu = page.locator('[data-test="product-sort-container"]')
    menu.select_option('za')
    expect(names).to_have_text(descending)
    menu.select_option('az')
    expect(names).to_have_text(ascending)


def amount(price_text):
    return Decimal(price_text.removeprefix('$'))

def test_sort_by_price(page):
    open_catalog(page)
    prices = page.locator('[data-test="inventory-item-price"]')
    expect(prices).to_have_count(6)
    original = prices.all_text_contents()
    low_to_high = sorted(original, key=amount)
    high_to_low = sorted(original, key=amount, reverse=True)
    assert low_to_high != high_to_low

    menu = page.locator('[data-test="product-sort-container"]')
    menu.select_option('lohi')
    expect(prices).to_have_text(low_to_high)
    menu.select_option('hilo')
    expect(prices).to_have_text(high_to_low)


def product_card(page,name):
    title = page.get_by_text(name, exact=True)
    return page.locator('[data-test="inventory-item"]').filter(has=title)

def open_cart(page):
    page.locator('[data-test="shopping-cart-link"]').click()
    expect(page.get_by_text("Your Cart", exact=True)).to_be_visible()

def test_add_bike_light(page):
    open_catalog(page)
    card = product_card(page, 'Sauce Labs Bike Light')
    card.get_by_role('button', name='Add to cart', exact=True).click()
    expect(card.get_by_role('button', name='Remove', exact=True)).to_be_visible()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text('1')

    open_cart(page)
    names = page.locator('[data-test="inventory-item-name"]')
    expect(names).to_have_text(['Sauce Labs Bike Light'])

@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Test.allTheThings() T-Shirt (Red)'])
def test_remove_from_catalog(page, name):
    open_catalog(page)
    card = product_card(page, name)
    card.get_by_role('button', name='Add to cart', exact=True).click()
    expect(card.get_by_role('button', name='Remove', exact=True)).to_be_visible()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_have_text('1')
    card.get_by_role('button', name='Remove', exact=True).click()
    expect(card.get_by_role('button', name='Add to cart', exact=True)).to_be_visible()
    expect(page.locator('[data-test="shopping-cart-badge"]')).to_be_hidden()

    open_cart(page)
    names = page.locator('[data-test="inventory-item-name"]')
    expect(names).to_have_count(0)


@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Sauce Labs Fleece Jacket'])
def test_product_details(page, name):
    open_catalog(page)
    card = product_card(page, name)
    title = card.locator('[data-test="inventory-item-name"]')
    expected_name = title.inner_text()
    expected_price = card.locator('[data-test="inventory-item-price"]').inner_text()
    title.click()

    expect(page.get_by_role('button', name='Back to products', exact=True)).to_be_visible()
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text(expected_name)
    expect(page.locator('[data-test="inventory-item-price"]')).to_have_text(expected_price)
