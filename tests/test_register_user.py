from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorisationModalWindowLocators as AuthoriseLocators
from locators import RegisteredModalWindowLocators as RegisteredLocators
from locators import MainPageLocators
import helpers
import data


class TestCreateUser:
    def test_create_user_successful(self, driver):
        driver.get(data.URL)
        email = helpers.generate_random_email()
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
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys('qwerty123')
        # вводим повторно пароль
        driver.find_element(*RegisteredLocators.REPEAT_PASSWORD_INPUT).send_keys('qwerty123')
        # нажимаем кнопку регистрации пользователя
        driver.find_element(*RegisteredLocators.CREATE_ACCOUNT_BUTTON).click()

        # ждем загрузку страницы и получаем элементы фотографии и имени пользователя
        element_name_user = WebDriverWait(driver, 3).until(EC.visibility_of_element_located
                                                           (MainPageLocators.USER_NAME))
        element_avatar_user = driver.find_element(*MainPageLocators.AVATAR_USER_ICON)
        # проверяем наличие элементов
        assert element_name_user.is_displayed() and element_avatar_user.is_displayed()


    def test_registration_is_not_by_mask(self, driver):
        driver.get(data.URL)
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
        driver.find_element(*RegisteredLocators.EMAIL_INPUT).send_keys('yandex.ru')
        # вводим пароль
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys('qwerty123')
        # вводим повторно пароль
        driver.find_element(*RegisteredLocators.REPEAT_PASSWORD_INPUT).send_keys('qwerty123')
        # нажимаем кнопку регистрации пользователя
        driver.find_element(*RegisteredLocators.CREATE_ACCOUNT_BUTTON).click()
        # дожидаемся появления красного выделения кнопок
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(
            RegisteredLocators.INPUT_ERROR))

        assert driver.find_element(*RegisteredLocators.ERROR_INPUT).text == 'Ошибка'

    def test_registration_of_an_existing_user(self, driver):
        # заранее создаем пользователя
        user = helpers.create_user(driver)
        driver.get(data.URL)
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
        driver.find_element(*RegisteredLocators.EMAIL_INPUT).send_keys(user['email'])
        # вводим пароль
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys(user['password'])
        # вводим повторно пароль
        driver.find_element(*RegisteredLocators.REPEAT_PASSWORD_INPUT).send_keys(user['password'])
        # нажимаем кнопку регистрации пользователя
        driver.find_element(*RegisteredLocators.CREATE_ACCOUNT_BUTTON).click()
        # дожидаемся появления красного выделения кнопок
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(
            RegisteredLocators.INPUT_ERROR))

        assert driver.find_element(*RegisteredLocators.ERROR_INPUT).text == 'Ошибка'