LOGIN_URL = "https://www.saucedemo.com/"
CATALOG_URL = "https://www.saucedemo.com/inventory.html"


def submit_login(page, username, password='secret_sauce'):
    page.get_by_placeholder('Username', exact=True).fill(username)
    page.get_by_placeholder('Password', exact=True).fill(password)
    page.get_by_role('button', name='Login', exact=True).click()