import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data import GUEST_ADVERTISEMENT_MESSAGE, WAIT_TIMEOUT
from helpers import click, visible
from locators import AdvertisementLocators, HomeLocators, ProfileLocators


class TestAdvertisement:
    def test_guest_cannot_create_advertisement(self, driver):
        click(driver, HomeLocators.PLACE_ADVERTISEMENT)
        title = visible(driver, AdvertisementLocators.GUEST_MODAL_TITLE)
        assert title.text == GUEST_ADVERTISEMENT_MESSAGE

    @pytest.mark.usefixtures("authenticated_user")
    def test_authorized_user_creates_advertisement_in_own_profile(
        self, driver, advertisement
    ):
        click(driver, HomeLocators.PLACE_ADVERTISEMENT)
        visible(driver, AdvertisementLocators.TITLE).send_keys(advertisement.title)
        visible(driver, AdvertisementLocators.DESCRIPTION).send_keys(
            advertisement.description
        )
        visible(driver, AdvertisementLocators.PRICE).send_keys(advertisement.price)
        click(driver, AdvertisementLocators.CATEGORY_DROPDOWN)
        click(driver, AdvertisementLocators.option(advertisement.category))
        click(driver, AdvertisementLocators.CITY_DROPDOWN)
        click(driver, AdvertisementLocators.option(advertisement.city))
        click(driver, AdvertisementLocators.condition_control(advertisement.condition))
        visible(driver, AdvertisementLocators.selected_condition(advertisement.condition))
        click(driver, AdvertisementLocators.PUBLISH)
        WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.invisibility_of_element_located(AdvertisementLocators.PUBLISH)
        )
        click(driver, HomeLocators.PROFILE)
        visible(driver, ProfileLocators.MY_ADVERTISEMENTS)
        card_title = visible(
            driver, ProfileLocators.advertisement_title(advertisement.title)
        )
        assert card_title.text == advertisement.title
