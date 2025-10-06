from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class InventoryPage(BasePage):
    ADD_TO_CART_BTN = (By.CSS_SELECTOR,".btn_inventory")
    CART_BADGE = (By.CSS_SELECTOR,".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR,"#shopping_cart_container")
    SORT_DROPDOWN = (By.CSS_SELECTOR,".product_sort_container")
    ITEM_NAMES = (By.CSS_SELECTOR,".inventory_item_name")
    BURGER_MENU = (By.CSS_SELECTOR,"#react-burger-menu-btn")
    LOGOUT_LINK = (By.CSS_SELECTOR,"#logout_sidebar_link")

    def add_first_item(self):
        self.driver.find_elements(*self.ADD_TO_CART_BTN)[0].click()


    def remove_first_item(self):
        self.driver.find_elements(*self.ADD_TO_CART_BTN)[0].click()

    def get_cart_badge(self):
        try:
            return self.get_text(self.CART_BADGE)
        except:
            return "0"
        
    def sort_z_to_a(self):
        select = Select(self.driver.find_element(*self.SORT_DROPDOWN))
        select.select_by_visible_text("Name (Z to A)")

    def get_items(self):
        return [item.text for item in self.driver.find_elements(*self.ITEM_NAMES)]

    def logout(self):
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)