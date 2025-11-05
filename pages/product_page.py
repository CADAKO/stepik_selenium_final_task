from .base_page import BasePage
from .locators import ProductPageLocators
from selenium.common.exceptions import NoAlertPresentException  # в начале файла


class ProductPage(BasePage):
    def add_to_cart(self):
        self.browser.find_element(*ProductPageLocators.ADD_TO_CART).click()

    def should_be_right_price_in_cart(self):
        product_price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
        amount_of_basket = self.browser.find_element(*ProductPageLocators.CART_AMOUNT).text
        assert product_price == amount_of_basket, "Wrong price added to cart"

    def should_be_right_product_added(self):
        product_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        name_in_basket = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME_ADDED_TO_CART).text
        assert product_name == name_in_basket, "Wrong name added to cart"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"

    def should_disappear_success_message(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is not disappear"


