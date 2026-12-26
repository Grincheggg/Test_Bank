from decimal import Decimal

from playwright.sync_api import Locator, Page, expect

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.steps.login_steps import LoginSteps



def open_catalog(page:Page)->CatalogPage:
    login = LoginSteps(page)
    login.sign_in('standard_user', 'secret_sauce')
    catalog = CatalogPage(page)
    expect(page).to_have_url(CatalogPage.URL)
    expect(catalog.title).to_have_text('Products')
    expect(catalog.title).to_be_visible()
    return catalog

def amount(price_text):
    return Decimal(price_text.removeprefix('$'))

def expect_items(items:Locator, names: list[str]):
    expect(items).to_have_count(len(names))
    for name in names:
        expect(items.get_by_text(name, exact=True)).to_be_visible()