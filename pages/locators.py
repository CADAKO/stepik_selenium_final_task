from selenium.webdriver.common.by import By


class LoginPageLocators():
    LOGIN_FORM = (By.ID, "login_form")
    REGISTER_FORM = (By.ID, "register_form")
    REGISTER_EMAIL_INPUT = (By.NAME, "registration-email")
    REGISTER_PASSWORD_INPUT1 = (By.NAME, "registration-password1")
    REGISTER_PASSWORD_INPUT2 = (By.NAME, "registration-password2")
    REGISTER_BTN = (By.NAME, "registration_submit")




class ProductPageLocators():
    ADD_TO_CART = (By.CLASS_NAME, "btn-add-to-basket")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product_main .price_color")
    CART_AMOUNT = (By.CSS_SELECTOR, ".alertinner p strong")
    PRODUCT_NAME_ADDED_TO_CART = (By.CSS_SELECTOR, ".alertinner strong")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert-success")


class BasePageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    LOGIN_LINK_INVALID = (By.CSS_SELECTOR, "#login_link_inc")
    BASKET_LINK = (By.CSS_SELECTOR, ".basket-mini a.btn-default")
    USER_ICON = (By.CSS_SELECTOR, ".icon-user")


class BasketPageLocators():
    BASKET_EMPTY_SIGN = (By.CSS_SELECTOR, ".content p")
    BASKET_ITEMS = (By.CSS_SELECTOR, ".basket-items")
