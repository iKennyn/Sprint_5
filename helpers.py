import random
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorisationModalWindowLocators as AuthoriseLocators
from locators import RegisteredModalWindowLocators as RegisteredLocators
from locators import MainPageLocators
import data

def generate_random_email(domain="yandex.ru", length=10):
    # Генерируем случайное имя пользователя
    username = f"user{random.randint(10000, 99999)}"
    return f"{username}@{domain}"

def generate_random_password(length=5):
    # Генерируем случайный пароль
    password = str(random.randint(100000, 999999))
    return f"{password}"


def create_user(driver):
    driver.get(data.URL)
    try:
        email = generate_random_email()
        password = generate_random_password()
        # найди кнопку "Вход и регистрация"
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        # найди кнопку "Нет аккаунта"
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable
                                       (AuthoriseLocators.NOT_ACCOUNT_BUTTON))
        driver.find_element(*AuthoriseLocators.NOT_ACCOUNT_BUTTON).click()
        # ждем появление модального окна регистрации
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located
                                       (AuthoriseLocators.MODAL_AUTHORISATION_WINDOW))
        # вводим email
        driver.find_element(*RegisteredLocators.EMAIL_INPUT).send_keys(email)
        # вводим пароль
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys(password)
        # вводим повторно пароль
        driver.find_element(*RegisteredLocators.REPEAT_PASSWORD_INPUT).send_keys(password)
        # нажимаем кнопку регистрации пользователя
        driver.find_element(*RegisteredLocators.CREATE_ACCOUNT_BUTTON).click()
        return {'email':email, 'password':password}
    except Exception as e:
        print(f"Ошибка при создании пользователя: {e}")
        raise