from pages.base_page import BasePage
from selenium.webdriver.common.by import By 

class CheckoutPage(BasePage):
    CHECKOUT_BTN = (By.ID,"checkout")
    FIRST_NAME = (By.ID,"first-name")
    LAST_NAME = (By.ID,"last-name")
    ZPI_CODE = (By.ID,"postal-code")
    CONTINUE_BTN = (By.ID,"continue")
    FINISH_BTN = (By.ID,"finish")
    CONFIRMATION = (By.CSS_SELECTOR,".complete-header")

    def checkout(self,fname,lname,zip):
        self.click(self.CHECKOUT_BTN)
        self.enter_text(self.FIRST_NAME,fname)
        self.enter_text(self.LAST_NAME,lname)
        self.enter_text(self.ZPI_CODE,zip)
        self.click(self.FINISH_BTN)
        self.click(self.CONTINUE_BTN)

    def get_confirmation(self):
        return self.get_text(self.CONFIRMATION)
