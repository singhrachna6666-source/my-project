from pages.inventory_page import InventoryPage

def test_logout(login):
    inv = InventoryPage(login)
    inv.logout()
    assert "saucedemo.com" in login.current_url