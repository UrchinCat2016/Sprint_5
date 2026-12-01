from dataclasses import dataclass, field
from secrets import token_hex
from uuid import uuid4


BASE_URL = "https://qa-desk.education-services.ru/"
WAIT_TIMEOUT = 15
DEFAULT_USER_NAME = "User."
REGISTRATION_ERROR = ("Ошибка", ("#ff6972",) * 3)
GUEST_ADVERTISEMENT_MESSAGE = "Чтобы разместить объявление, авторизуйтесь"
INVALID_EMAIL_TEMPLATES = ("{token}.example.com", "{token}@", "@{token}.com")


@dataclass(frozen=True)
class User:
    email: str = field(repr=False)
    password: str = field(repr=False)


def make_user():
    return User(f"student{uuid4().hex}@example.com", f"Qa5!{token_hex(6)}")


@dataclass(frozen=True)
class Advertisement:
    title: str = field(default_factory=lambda: f"Книга Sprint5 {uuid4().hex[:12]}")
    description: str = "Учебное объявление для проверки формы."
    price: str = "100"
    category: str = "Книги"
    city: str = "Казань"
    condition: str = "Б/У"
