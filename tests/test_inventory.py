from pages.inventory_page import InventoryPage
from selenium.webdriver.support.ui import WebDriverWait

def test_add_to_cart_single(login):
    inv = InventoryPage(login)
    inv.add_first_item()
    assert inv.get_cart_badge() == "1"

def test_remove_from_cart(login):
    inv = InventoryPage(login)
    inv.add_first_item()
    inv.remove_first_item()
    # WebDriverWait(login, 5).until(
    #     lambda driver: inv.get_cart_badge() == "0"
    # )
    assert inv.get_cart_badge() == "0"
