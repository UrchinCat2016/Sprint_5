from selenium.webdriver.common.by import By


class HomeLocators:
    LOGIN = (By.XPATH, "//button[text()='Вход и регистрация']")
    PLACE_ADVERTISEMENT = (By.XPATH, "//button[text()='Разместить объявление']")
    LOGOUT = (By.XPATH, "//button[text()='Выйти']")
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    AVATAR = (By.CSS_SELECTOR, "button.circleSmall svg")
    PROFILE = (By.CSS_SELECTOR, "button.circleSmall")
    SEARCH = (By.CSS_SELECTOR, "input[placeholder='Я хочу купить...']")


class AuthLocators:
    LOGIN_TITLE = (By.XPATH, "//h1[text()='Войти']")
    REGISTRATION_TITLE = (By.XPATH, "//h1[text()='Зарегистрироваться']")
    NO_ACCOUNT = (By.XPATH, "//button[text()='Нет аккаунта']")
    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    CONFIRM_PASSWORD = (By.NAME, "submitPassword")
    CREATE_ACCOUNT = (By.XPATH, "//button[text()='Создать аккаунт']")
    SIGN_IN = (By.XPATH, "//button[text()='Войти']")
    EMAIL_ERROR = (By.XPATH, "//span[text()='Ошибка']")
    REGISTRATION_FIELDS = (
        By.XPATH,
        "//input[@name='email' or @name='password' or @name='submitPassword']/parent::div",
    )


class AdvertisementLocators:
    GUEST_MODAL_TITLE = (
        By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление')]"
    )
    TITLE = (By.CSS_SELECTOR, "input[placeholder='Название']")
    DESCRIPTION = (By.CSS_SELECTOR, "textarea[name='description']")
    PRICE = (By.CSS_SELECTOR, "input[name='price']")
    CATEGORY_DROPDOWN = (
        By.XPATH, "//input[@name='category']/following-sibling::button"
    )
    CITY_DROPDOWN = (By.XPATH, "//input[@name='city']/following-sibling::button")
    PUBLISH = (By.XPATH, "//button[text()='Опубликовать']")

    @staticmethod
    def option(text):
        return By.XPATH, f"//button[normalize-space()='{text}']"

    @staticmethod
    def condition_control(text):
        return By.XPATH, f"//input[@name='condition' and @value='{text}']/following-sibling::div"

    @staticmethod
    def selected_condition(text):
        return (
            By.XPATH,
            f"//input[@name='condition' and @value='{text}']"
            "/following-sibling::div[contains(@class, 'inputActive')]",
        )


class ProfileLocators:
    MY_ADVERTISEMENTS = (By.XPATH, "//h1[text()='Мои объявления']")

    @staticmethod
    def advertisement_title(title):
        return (
            By.XPATH,
            f"//h1[normalize-space()='Мои объявления']/parent::div"
            f"//h2[normalize-space()='{title}']",
        )
