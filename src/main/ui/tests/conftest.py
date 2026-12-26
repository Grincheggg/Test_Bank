import pytest
from playwright.sync_api import Page
from collections.abc import Callable

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.shop import open_catalog
from src.main.ui.steps.basket_steps import BasketSteps
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.products import JACKET
from src.main.ui.steps.checkout_steps import CheckoutSteps
from src.main.ui.steps.login_steps import LoginSteps

@pytest.fixture
def catalog(page: Page) -> CatalogPage:
    return open_catalog(page)

@pytest.fixture
def catalog_steps(catalog: CatalogPage) -> CatalogSteps:
    return CatalogSteps(catalog)


@pytest.fixture
def basket_with_items(catalog_steps: CatalogSteps) -> Callable[[list[str]], BasketSteps]:
    def prepare(names: list[str]) -> BasketSteps:
        basket = catalog_steps.open_basket_with(names)
        actions = BasketSteps(basket)
        actions.expect_contents(names)
        return actions
    return prepare


@pytest.fixture
def checkout_form(basket_with_items:Callable[[list[str]], BasketSteps] ) -> CheckoutSteps:
    actions = basket_with_items([JACKET])
    return actions.start_checkout()

@pytest.fixture
def login_steps(page: Page) -> LoginSteps:
    return LoginSteps(page)