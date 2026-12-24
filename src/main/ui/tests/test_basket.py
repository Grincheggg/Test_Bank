from decimal import Decimal

from playwright.sync_api import expect

from src.main.ui.shop import amount, open_catalog

BACKPACK = "Sauce Labs Backpack"
JACKET = "Sauce Labs Fleece Jacket"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"
RED_SHIRT = "Test.allTheThings() T-Shirt (Red)"

def expect_items(items, names):
    expect(items).to_have_count(len(names))
    for name in names:
        expect(items.get_by_text(name, exact=True)).to_be_visible()


def test_add_item_and_check_in_cart(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(BACKPACK)
    basket = catalog.open_cart()

    expect_items(basket.items, [BACKPACK])

def test_add_items_and_check_in_cart(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(JACKET)
    catalog.add_to_cart(BOLT_SHIRT)
    basket = catalog.open_cart()

    expect_items(basket.items, [JACKET, BOLT_SHIRT])


def test_remove_item_from_cart(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(JACKET)
    basket = catalog.open_cart()
    expect_items(basket.items, [JACKET])

    basket.remove_item(JACKET)
    expect(basket.title).to_have_text('Your Cart')
    expect_items(basket.items, [])


def test_remove_items_from_cart(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(BACKPACK)
    catalog.add_to_cart(RED_SHIRT)
    basket = catalog.open_cart()
    expect_items(basket.items, [BACKPACK, RED_SHIRT])

    basket.remove_item(BACKPACK)
    expect_items(basket.items, [RED_SHIRT])

    basket.remove_item(RED_SHIRT)
    expect(basket.title).to_have_text('Your Cart')
    expect_items(basket.items, [])


def test_checkout_multiple_items(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(JACKET)
    catalog.add_to_cart(BOLT_SHIRT)
    basket = catalog.open_cart()
    expect_items(basket.items, [JACKET, BOLT_SHIRT])

    expect(basket.quantities).to_have_text(['1', '1'])
    expect(basket.prices).to_have_count(2)
    subtotal = sum(amount(text) for text in basket.prices.all_text_contents())

    checkout = basket.start_checkout()
    checkout.submit_information('Test', 'User', '12345')
    expect_items(checkout.items, [JACKET, BOLT_SHIRT])

    expect(checkout.title).to_have_text('Checkout: Overview')
    expect_items(checkout.items, [JACKET, BOLT_SHIRT])
    tax = Decimal('5.28')
    expect(checkout.subtotal).to_have_text(f'Item total: ${subtotal:.2f}')
    expect(checkout.tax).to_have_text(f'Tax: ${tax:.2f}')
    expect(checkout.total).to_have_text(f'Total: ${subtotal + tax:.2f}')

    checkout.finish()
    expect(checkout.confirmation).to_have_text('Thank you for your order!')



def test_checkout_without_postal_code(page):
    catalog = open_catalog(page)
    catalog.add_to_cart(JACKET)
    basket = catalog.open_cart()
    expect_items(basket.items, [JACKET])

    checkout = basket.start_checkout()
    checkout.submit_information('Test', 'User', '')

    expect(checkout.error).to_have_text('Error: Postal Code is required')
    expect(checkout.title).to_have_text('Checkout: Your Information')