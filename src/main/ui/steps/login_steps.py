import allure
from playwright.sync_api import Page

from src.main.ui.pages.login_page import LoginPage


class LoginSteps:
    def __init__(self, page:Page) -> None:
        self.form = LoginPage(page)

    def sign_in(self, username: str, password: str) -> None:
        with allure.step(f'Войти как {username}'):
            self.form.open()
            self.form.login(username, password)


