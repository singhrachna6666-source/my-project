# fixure for driver setup

import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login('standard_user','secret_sauce')
    return driver



