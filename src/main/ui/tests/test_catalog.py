import pytest
from playwright.sync_api import expect

from src.main.ui.shop import amount, open_cart, open_catalog, product_card


def test_six_products_are_visible(page):
    catalog = open_catalog(page)
    expect(catalog.cards).to_have_count(6)


def test_sort_by_name(page):
    catalog = open_catalog(page)
    expect(catalog.names).to_have_count(6)
    original = catalog.names.all_text_contents()
    ascending = sorted(original)
    descending = sorted(original, reverse=True)
    assert ascending != descending

    catalog.sort_by('za')
    expect(catalog.names).to_have_text(descending)
    catalog.sort_by('az')
    expect(catalog.names).to_have_text(ascending)


def test_sort_by_price(page):
    catalog = open_catalog(page)
    expect(catalog.cards).to_have_count(6)
    original = catalog.prices.all_text_contents()
    low_to_high = sorted(original, key=amount)
    high_to_low = sorted(original, key=amount, reverse=True)
    assert low_to_high != high_to_low

    catalog.sort_by('lohi')
    expect(catalog.prices).to_have_text(low_to_high)
    catalog.sort_by('hilo')
    expect(catalog.prices).to_have_text(high_to_low)



def test_add_bike_light(page):
    catalog = open_catalog(page)
    name = 'Sauce Labs Bike Light'
    catalog.add_to_cart(name)
    expect(catalog.remove_button(name)).to_be_visible()
    expect(catalog.badge).to_have_text('1')

    catalog.open_cart()
    names = page.locator('[data-test="inventory-item-name"]')
    expect(names).to_have_text([name])


def test_add_red_shirt(page):
    catalog = open_catalog(page)
    name = 'Test.allTheThings() T-Shirt (Red)'
    catalog.add_to_cart(name)

    expect(catalog.remove_button(name)).to_be_visible()
    expect(catalog.badge).to_have_text('1')

@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Test.allTheThings() T-Shirt (Red)'])
def test_remove_from_catalog(page,name):
    catalog = open_catalog(page)
    catalog.add_to_cart(name)
    expect(catalog.badge).to_have_text('1')

    catalog.remove_from_cart(name)
    expect(catalog.badge).to_be_hidden()
    expect(catalog.add_button(name)).to_be_visible()

    catalog.open_cart()
    expect(page.locator('[data-test="inventory-item"]')).to_have_count(0)


@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Sauce Labs Fleece Jacket'])
def test_product_details(page, name):
    catalog = open_catalog(page)
    card = catalog.card(name)
    title = card.get_by_text(name, exact=True)
    expected_name = title.inner_text()
    expected_price = card.locator('[data-test="inventory-item-price"]').inner_text()
    title.click()

    expect(page.get_by_role('button', name='Back to products', exact=True)).to_be_visible()
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text(expected_name)
    expect(page.locator('[data-test="inventory-item-price"]')).to_have_text(expected_price)
