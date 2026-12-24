import pytest
from playwright.sync_api import expect

from src.main.ui.shop import amount,  open_catalog
from src.main.ui.steps.catalog_steps import CatalogSteps


def test_six_products_are_visible(page):
    catalog = open_catalog(page)
    expect(catalog.cards).to_have_count(6)


def test_sort_by_name(page):
    catalog = open_catalog(page)
    expect(catalog.names).to_have_count(6)
    steps = CatalogSteps(catalog)
    original = catalog.names.all_text_contents()
    ascending = sorted(original)
    descending = sorted(original, reverse=True)
    assert ascending != descending

    steps.sort_and_expect('za', catalog.names, descending)
    steps.sort_and_expect('az', catalog.names, ascending)


def test_sort_by_price(page):
    catalog = open_catalog(page)
    expect(catalog.cards).to_have_count(6)
    steps = CatalogSteps(catalog)
    original = catalog.prices.all_text_contents()
    low_to_high = sorted(original, key=amount)
    high_to_low = sorted(original, key=amount, reverse=True)
    assert low_to_high != high_to_low

    steps.sort_and_expect('lohi', catalog.prices, low_to_high)
    steps.sort_and_expect('hilo', catalog.prices, high_to_low)

def test_add_bike_light(page):
    catalog = open_catalog(page)
    name = 'Sauce Labs Bike Light'
    steps = CatalogSteps(catalog)
    steps.add_product(name)
    expect(catalog.badge).to_have_text('1')

    basket = catalog.open_cart()
    expect(basket.names).to_have_text([name])


@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Test.allTheThings() T-Shirt (Red)'])
def test_remove_from_catalog(page,name):
    catalog = open_catalog(page)
    steps = CatalogSteps(catalog)
    steps.add_product(name)
    expect(catalog.badge).to_have_text('1')

    steps.remove_product(name)
    expect(catalog.badge).to_be_hidden()

    basket = catalog.open_cart()
    expect(basket.items).to_have_count(0)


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
