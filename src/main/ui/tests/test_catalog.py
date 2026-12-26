import pytest
from playwright.sync_api import expect

from src.main.ui.shop import amount,  open_catalog
from src.main.ui.steps.catalog_steps import CatalogSteps


def test_six_products_are_visible(catalog):
    expect(catalog.cards).to_have_count(6)


def test_sort_by_name(catalog, catalog_steps):
    expect(catalog.names).to_have_count(6)
    original = catalog.names.all_text_contents()
    ascending = sorted(original)
    descending = sorted(original, reverse=True)
    assert ascending != descending

    catalog_steps.sort_and_expect('za', catalog.names, descending)
    catalog_steps.sort_and_expect('az', catalog.names, ascending)


def test_sort_by_price(catalog, catalog_steps):
    expect(catalog.cards).to_have_count(6)
    original = catalog.prices.all_text_contents()
    low_to_high = sorted(original, key=amount)
    high_to_low = sorted(original, key=amount, reverse=True)
    assert low_to_high != high_to_low

    catalog_steps.sort_and_expect('lohi', catalog.prices, low_to_high)
    catalog_steps.sort_and_expect('hilo', catalog.prices, high_to_low)

def test_add_bike_light(catalog, catalog_steps):
    name = 'Sauce Labs Bike Light'
    catalog_steps.add_product(name)
    expect(catalog.badge).to_have_text('1')

    basket = catalog.open_cart()
    expect(basket.names).to_have_text([name])


@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Test.allTheThings() T-Shirt (Red)'])
def test_remove_from_catalog(catalog, catalog_steps,name):
    catalog_steps.add_product(name)
    expect(catalog.badge).to_have_text('1')
    catalog_steps.remove_product(name)
    expect(catalog.badge).to_be_hidden()
    basket = catalog.open_cart()
    expect(basket.items).to_have_count(0)


@pytest.mark.parametrize('name', ['Sauce Labs Onesie', 'Sauce Labs Fleece Jacket'])
def test_product_details(page,catalog, name):
    card = catalog.card(name)
    title = card.get_by_text(name, exact=True)
    expected_name = title.inner_text()
    expected_price = card.locator('[data-test="inventory-item-price"]').inner_text()
    title.click()

    expect(page.get_by_role('button', name='Back to products', exact=True)).to_be_visible()
    expect(page.locator('[data-test="inventory-item-name"]')).to_have_text(expected_name)
    expect(page.locator('[data-test="inventory-item-price"]')).to_have_text(expected_price)
