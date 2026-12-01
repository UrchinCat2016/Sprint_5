from secrets import token_hex
from uuid import uuid4

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.color import Color
from selenium.webdriver.support.ui import WebDriverWait

from data import Advertisement, User, WAIT_TIMEOUT
from locators import AuthLocators, HomeLocators


def make_user():
    return User(f"student{uuid4().hex}@example.com", f"Qa5!{token_hex(6)}")


def make_advertisement():
    return Advertisement(title=f"Книга Sprint5 {uuid4().hex[:12]}")


def visible(driver, locator):
    return WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.visibility_of_element_located(locator)
    )


def click(driver, locator):
    WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.element_to_be_clickable(locator)
    ).click()


def open_registration(driver):
    click(driver, HomeLocators.LOGIN)
    click(driver, AuthLocators.NO_ACCOUNT)
    visible(driver, AuthLocators.REGISTRATION_TITLE)


def fill_registration(driver, user):
    visible(driver, AuthLocators.EMAIL).send_keys(user.email)
    driver.find_element(*AuthLocators.PASSWORD).send_keys(user.password)
    driver.find_element(*AuthLocators.CONFIRM_PASSWORD).send_keys(user.password)


def wait_for_authorized_home(driver):
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(EC.invisibility_of_element_located(AuthLocators.REGISTRATION_TITLE))
    wait.until(EC.invisibility_of_element_located(AuthLocators.LOGIN_TITLE))
    visible(driver, HomeLocators.AVATAR)
    visible(driver, HomeLocators.SEARCH)
    return visible(driver, HomeLocators.USER_NAME).text


def register_user(driver, user):
    open_registration(driver)
    fill_registration(driver, user)
    click(driver, AuthLocators.CREATE_ACCOUNT)
    return wait_for_authorized_home(driver)


def log_in(driver, user):
    click(driver, HomeLocators.LOGIN)
    visible(driver, AuthLocators.LOGIN_TITLE)
    visible(driver, AuthLocators.EMAIL).send_keys(user.email)
    driver.find_element(*AuthLocators.PASSWORD).send_keys(user.password)
    click(driver, AuthLocators.SIGN_IN)
    return wait_for_authorized_home(driver)


def log_out(driver):
    click(driver, HomeLocators.LOGOUT)
    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(EC.invisibility_of_element_located(HomeLocators.USER_NAME))
    wait.until(EC.invisibility_of_element_located(HomeLocators.AVATAR))
    return visible(driver, HomeLocators.LOGIN).text


def registration_error_state(driver):
    error = visible(driver, AuthLocators.EMAIL_ERROR)
    fields = driver.find_elements(*AuthLocators.REGISTRATION_FIELDS)
    borders = tuple(
        Color.from_string(item.value_of_css_property("border-color")).hex
        for item in fields
    )
    return error.text, borders
