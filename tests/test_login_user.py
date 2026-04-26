from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import RegisteredModalWindowLocators as RegisteredLocators
from locators import MainPageLocators
import helpers
import data

class TestLoginUser:
    def test_login_user(self, driver):
        # заранее создаем пользователя
        email = helpers.create_user(driver)
        driver.get(data.URL)
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable
                                       (RegisteredLocators.EMAIL_INPUT)).send_keys(email['email'])
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys(email['password'])
        driver.find_element(*RegisteredLocators.ENTER_INPUT).click()
        # ждем загрузку страницы и получаем элементы фотографии и имени пользователя
        element_name_user = WebDriverWait(driver, 3).until(EC.visibility_of_element_located
                                                           (MainPageLocators.USER_NAME))
        element_avatar_user = driver.find_element(*MainPageLocators.AVATAR_USER_ICON)
        # проверяем наличие элементов
        assert element_name_user.is_displayed() and element_avatar_user.is_displayed()