import pytest
import allure
from playwright.sync_api import expect

from src.main.ui.steps.login_steps import LoginSteps
from src.main.ui.pages.login_page import LoginPage
from src.main.ui.pages.catalog_page import CatalogPage





def test_standard_user_can_log_in(page):
    login = LoginSteps(page)
    login.sign_in('standard_user', 'secret_sauce')

    with allure.step('Проверить открытие каталога'):
        catalog = CatalogPage(page)
        expect(page).to_have_url(CatalogPage.URL)
        expect(catalog.title).to_have_text('Products')
        expect(catalog.title).to_be_visible()


def test_locked_out_user_cannot_log_in(page):
    login = LoginSteps(page)
    login.sign_in('locked_out_user', 'secret_sauce')
    with allure.step('Проверить отказ во входе'):
        expect(page).to_have_url(LoginPage.URL)
        expect(login.form.error_message).to_be_visible()
        expect(login.form.error_message).to_have_text('Epic sadface: Sorry, this user has been locked out.')


@pytest.mark.parametrize('username', ['standard_user', 'visual_user'])
def test_logout(page, username):
    login = LoginSteps(page)
    login.sign_in(username, 'secret_sauce')
    expect(page).to_have_url(CatalogPage.URL)

    with allure.step('Выйти из каталога'):
        catalog = CatalogPage(page)
        catalog.logout()
        expect(page).to_have_url(LoginPage.URL)
        expect(login.form.login_button).to_be_visible()

    with allure.step('Проверить доступ к каталогу после выхода'):
        page.goto(CatalogPage.URL)
        expect(page).to_have_url(LoginPage.URL)