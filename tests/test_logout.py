import pytest

from helpers import log_out
from locators import HomeLocators


class TestLogout:
    @pytest.mark.usefixtures("authenticated_user")
    def test_logout_hides_user_and_shows_login_button(self, driver):
        login_button_text = log_out(driver)
        actual = (
            login_button_text,
            len(driver.find_elements(*HomeLocators.USER_NAME)),
            len(driver.find_elements(*HomeLocators.AVATAR)),
        )
        assert actual == ("Вход и регистрация", 0, 0)
