import pytest

from data import DEFAULT_USER_NAME, INVALID_EMAIL_TEMPLATES, REGISTRATION_ERROR
from helpers import (
    click, fill_registration, open_registration, register_user,
    registration_error_state, visible,
)
from locators import AuthLocators


class TestRegistration:
    def test_registration_with_new_email_shows_user_on_homepage(self, driver, new_user):
        actual_name = register_user(driver, new_user)
        assert actual_name == DEFAULT_USER_NAME

    @pytest.mark.parametrize("email_template", INVALID_EMAIL_TEMPLATES)
    def test_registration_with_invalid_email_marks_all_fields_red(
        self, driver, new_user, email_template
    ):
        open_registration(driver)
        email = email_template.format(token=new_user.email.split("@")[0])
        visible(driver, AuthLocators.EMAIL).send_keys(email)
        click(driver, AuthLocators.CREATE_ACCOUNT)
        assert registration_error_state(driver) == REGISTRATION_ERROR

    def test_registration_with_existing_email_marks_all_fields_red(
        self, driver, registered_user
    ):
        open_registration(driver)
        fill_registration(driver, registered_user)
        click(driver, AuthLocators.CREATE_ACCOUNT)
        assert registration_error_state(driver) == REGISTRATION_ERROR
