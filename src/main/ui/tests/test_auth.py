import pytest
from playwright.sync_api import expect

from src.main.ui.pages.login_page import LoginPage
from src.main.ui.pages.catalog_page import CatalogPage





def test_standard_user_can_log_in(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login('standard_user', 'secret_sauce')

    catalog = CatalogPage(page)
    expect(page).to_have_url(CatalogPage.URL)
    expect(catalog.title).to_have_text('Products')
    expect(catalog.title).to_be_visible()


def test_locked_out_user_cannot_log_in(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login('locked_out_user', 'secret_sauce')
    expect(page).to_have_url(LoginPage.URL)
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text('Epic sadface: Sorry, this user has been locked out.')


@pytest.mark.parametrize('username', ['standard_user', 'visual_user'])
def test_logout(page, username):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, 'secret_sauce')
    expect(page).to_have_url(CatalogPage.URL)

    catalog = CatalogPage(page)
    catalog.logout()

    expect(page).to_have_url(LoginPage.URL)
    expect(login_page.login_button).to_be_visible()

    page.goto(CatalogPage.URL)
    expect(page).to_have_url(LoginPage.URL)