from pages.login_page import LoginPage

def test_login_valid(driver):
    driver.get('https://www.saucedemo.com/')
    login_page = LoginPage(driver)
    login_page.login('standard_user','secret_sauce')
    # verify inventory page loaded
    assert "inventory.html" in driver.current_url

def test_login_invalid(driver):
    driver.get('https://www.saucedemo.com/')
    login_page = LoginPage(driver)
    login_page.login('wrong-username','wrong-password')

    assert "Username and password do not match" in login_page.get_error_msg()
