import pytest
from selenium import webdriver

from data import BASE_URL
from helpers import (
    log_in, log_out, make_advertisement, make_user, register_user, visible,
)
from locators import HomeLocators


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Запуск Chrome без окна")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--remote-debugging-pipe")
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(30)
        browser.get(BASE_URL)
        visible(browser, HomeLocators.LOGIN)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def new_user():
    return make_user()


@pytest.fixture
def registered_user(driver, new_user):
    register_user(driver, new_user)
    log_out(driver)
    return new_user


@pytest.fixture
def authenticated_user(driver, registered_user):
    log_in(driver, registered_user)


@pytest.fixture
def advertisement():
    return make_advertisement()
