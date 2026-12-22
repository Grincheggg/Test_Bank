from decimal import Decimal

from playwright.sync_api import expect

from src.main.ui.shop import add_to_cart, amount, open_cart, open_catalog, product_card

BACKPACK = "Sauce Labs Backpack"
JACKET = "Sauce Labs Fleece Jacket"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"
RED_SHIRT = "Test.allTheThings() T-Shirt (Red)"

def expect_items(page, names):
    rows = page.locator('[data-test="inventory-item"]')
    expect(rows).to_have_count(len(names))
    for name in names:
        expect(product_card(page, name)).to_be_visible()


def test_add_item_and_check_in_cart(page):
    open_catalog(page)
    add_to_cart(page, BACKPACK)
    open_cart(page)

    expect_items(page, [BACKPACK])

def test_add_items_and_check_in_cart(page):
    open_catalog(page)
    add_to_cart(page, JACKET)
    add_to_cart(page, BOLT_SHIRT)
    open_cart(page)

    expect_items(page, [JACKET, BOLT_SHIRT])


def test_remove_item_from_cart(page):
    open_catalog(page)
    add_to_cart(page, JACKET)
    open_cart(page)
    expect_items(page, [JACKET])

    row = product_card(page, JACKET)
    row.get_by_role('button',name='Remove', exact=True).click()
    expect(page.locator('[data-test="title"]')).to_have_text('Your Cart')
    expect_items(page, [])


def test_remove_items_from_cart(page):
    open_catalog(page)
    add_to_cart(page, BACKPACK)
    add_to_cart(page, RED_SHIRT)
    open_cart(page)
    expect_items(page, [BACKPACK, RED_SHIRT])

    shirt = product_card(page, RED_SHIRT)
    shirt.get_by_role('button', name='Remove', exact=True).click()
    expect_items(page, [BACKPACK])
    backpack = product_card(page, BACKPACK)
    backpack.get_by_role('button', name='Remove', exact=True).click()
    expect(page.locator('[data-test="title"]')).to_have_text('Your Cart')
    expect_items(page, [])


def test_checkout_multiple_items(page):
    open_catalog(page)
    add_to_cart(page,JACKET)
    add_to_cart(page,BOLT_SHIRT)
    open_cart(page)
    expect_items(page, [JACKET, BOLT_SHIRT])

    quantities = page.locator("[data-test='item-quantity']")
    expect(quantities).to_have_text(["1", "1"])
    prices = page.locator("[data-test='inventory-item-price']")
    expect(prices).to_have_count(2)
    subtotal = sum(amount(text) for text in prices.all_text_contents())

    page.get_by_role('button', name='Checkout', exact=True).click()
    expect(page.locator('[data-test="title"]')).to_have_text('Checkout: Your Information')

    page.get_by_placeholder('First Name', exact=True).fill('Test')
    page.get_by_placeholder('Last Name', exact=True).fill('User')
    page.get_by_placeholder('Zip/Postal Code', exact=True).fill('12345')

    page.get_by_role("button", name="Continue", exact=True).click()

    expect(page.locator('[data-test="title"]')).to_have_text('Checkout: Overview')

    expect_items(page, [JACKET, BOLT_SHIRT])

    tax = Decimal('5.28')
    expect(page.locator('[data-test="subtotal-label"]')).to_have_text(f'Item total: ${subtotal:.2f}')
    expect(page.locator('[data-test="tax-label"]')).to_have_text(f'Tax: ${tax:.2f}')
    expect(page.locator('[data-test="total-label"]')).to_have_text(f'Total: ${tax + subtotal:.2f}')
    page.get_by_role('button', name='Finish', exact=True).click()

    expect(page.locator('[data-test="title"]')).to_have_text('Checkout: Complete!')
    expect(page.locator('[data-test="complete-header"]')).to_have_text('Thank you for your order!')


def test_chekout_without_postal_code(page):
    open_catalog(page)
    add_to_cart(page,JACKET)
    open_cart(page)
    expect_items(page, [JACKET])

    page.get_by_role('button', name='Checkout', exact=True).click()
    page.get_by_placeholder('First Name', exact=True).fill('Test')
    page.get_by_placeholder('Last Name', exact=True).fill('User')
    page.get_by_role("button", name="Continue", exact=True).click()

    expect(page.locator("[data-test='error']")).to_have_text("Error: Postal Code is required")
    expect(page.locator("[data-test='title']")).to_have_text("Checkout: Your Information")