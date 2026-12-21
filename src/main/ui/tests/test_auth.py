import pytest
from playwright.sync_api import expect
from src.main.ui.login import CATALOG_URL, LOGIN_URL, submit_login



def test_standard_user_can_log_in(page):
    page.goto(LOGIN_URL)
    submit_login(page, 'standard_user')

    expect(page).to_have_url(CATALOG_URL)
    expect(page.get_by_text('Products', exact=True)).to_be_visible()


def test_locked_out_user_cannot_log_in(page):
    page.goto(LOGIN_URL)
    submit_login(page, 'locked_out_user')

    error = page.locator('[data-test="error"]')
    expect(error).to_be_visible()
    expect(error).to_have_text('Epic sadface: Sorry, this user has been locked out.')
    expect(page).to_have_url(LOGIN_URL)

@pytest.mark.parametrize('username', ['standard_user', 'visual_user'])
def test_logout(page, username):
    page.goto(LOGIN_URL)
    submit_login(page, username)

    expect(page).to_have_url(CATALOG_URL)
    expect(page.get_by_text('Products', exact=True)).to_be_visible()

    page.get_by_role('button', name="Open Menu", exact=True).click()
    page.locator('#logout_sidebar_link').click()

    expect(page).to_have_url(LOGIN_URL)
    expect(page.get_by_role('button', name='Login', exact=True)).to_be_visible()

    page.goto(CATALOG_URL)
    expect(page).to_have_url(LOGIN_URL)