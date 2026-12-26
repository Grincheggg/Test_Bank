from decimal import Decimal

from playwright.sync_api import expect

from src.main.ui.shop import expect_items
from src.main.ui.steps.basket_steps import BasketSteps
from src.main.ui.products import BACKPACK, BOLT_SHIRT, JACKET, RED_SHIRT


def test_add_item_and_check_in_cart(catalog_steps):
    basket = catalog_steps.open_basket_with([BACKPACK])
    actions = BasketSteps(basket)

    actions.expect_contents([BACKPACK])

def test_add_items_and_check_in_cart(catalog_steps):
    basket = catalog_steps.open_basket_with([JACKET, BOLT_SHIRT])
    actions = BasketSteps(basket)

    actions.expect_contents([JACKET, BOLT_SHIRT])


def test_remove_item_from_cart(basket_with_items):
    actions = basket_with_items([JACKET])

    actions.remove_product(JACKET)
    actions.expect_contents([])


def test_remove_items_from_cart(basket_with_items):
    actions = basket_with_items([BACKPACK, RED_SHIRT])

    actions.remove_product(BACKPACK)
    actions.expect_contents([RED_SHIRT])

    actions.remove_product(RED_SHIRT)
    actions.expect_contents([])



def test_checkout_multiple_items(basket_with_items):
    actions = basket_with_items([JACKET, BOLT_SHIRT])
    subtotal = actions.subtotal_for_single_units(2)

    order = actions.start_checkout()
    order.submit_information('Test', 'User', '12345')

    expect(order.checkout.title).to_have_text('Checkout: Overview')
    expect_items(order.checkout.items, [JACKET, BOLT_SHIRT])
    order.expect_totals(subtotal, Decimal('5.28'))

    order.finish_order()


def test_checkout_without_postal_code(checkout_form):
    checkout_form.submit_information('Test', 'User', '')

    expect(checkout_form.checkout.error).to_have_text('Error: Postal Code is required')
    expect(checkout_form.checkout.title).to_have_text('Checkout: Your Information')