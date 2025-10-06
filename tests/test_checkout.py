from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
import time

def test_checkout(login):
    inv = InventoryPage(login)
    inv.add_first_item()
    inv.click(inv.CART_LINK)

    checkout = CheckoutPage(login)
    time.sleep(4)
    checkout.checkout("rachna","singh","282002")
    time.sleep(10)
    assert checkout.get_confirmation() == "Thank you for your order!"
