from data import DEFAULT_USER_NAME
from helpers import log_in


class TestLogin:
    def test_login_shows_user_on_homepage(self, driver, registered_user):
        actual_name = log_in(driver, registered_user)
        assert actual_name == DEFAULT_USER_NAME
