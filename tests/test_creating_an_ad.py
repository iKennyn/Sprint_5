from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

import helpers
from locators import AuthorisationModalWindowLocators as AuthorisationLocators, MyProfileLocators
from locators import RegisteredModalWindowLocators as RegisteredLocators
from locators import NewADLocators as ADLocators
from locators import MyProfileLocators as MyProfile
from locators import MainPageLocators
import data


class TestCreatingAd:
    def test_creating_ad_not_authorise_user(self, driver):
        driver.get(data.URL)
        # найди кнопку "Размести объявление"
        driver.find_element(*MainPageLocators.PLACE_AN_AD_BUTTON).click()
        # проверка модального окна
        element = (WebDriverWait(driver, 3).until
                   (EC.visibility_of_element_located
                    (AuthorisationLocators.HEADER_OF_MODAL_AUTHORISATION_WINDOW)))
        assert element.get_attribute('textContent') == 'Чтобы разместить объявление, авторизуйтесь'


    def test_creating_ad_authorise_user(self, driver):
        email = helpers.create_user(driver)
        driver.get(data.URL)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON)).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located
                                       (RegisteredLocators.EMAIL_INPUT)).send_keys(email['email'])
        driver.find_element(*RegisteredLocators.PASSWORD_INPUT).send_keys(email['password'])
        driver.find_element(*RegisteredLocators.ENTER_INPUT).click()
        # ждем загрузку страницы, по элементу имени пользователя
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located
                                                           (MainPageLocators.USER_NAME))
        driver.find_element(*MainPageLocators.PLACE_AN_AD_BUTTON).click()
        # ждем появления страницы создания объявления
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ADLocators.HEADER_NAME))
        # заполняем информацию по объявлению
        driver.find_element(*ADLocators.NAME_INPUT).send_keys('Nintendo Switch')
        driver.find_element(*ADLocators.DROP_DOWN_MENU_CATEGORY).click()
        driver.find_element(*ADLocators.CATEGORY_TECHNOLOGY).click()
        driver.find_element(*ADLocators.RADIO_BUTTON_USED).click()
        driver.find_element(*ADLocators.DROP_DOWN_MENU_CITY).click()
        driver.find_element(*ADLocators.CITY).click()
        driver.find_element(*ADLocators.TEXT_AREA).send_keys("Приставка_._12345.-ABC//@75941''-=?/")
        driver.find_element(*ADLocators.COST).send_keys(21000)
        # публикуем объявление
        driver.find_element(*ADLocators.TO_PUBLISH_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(ADLocators.HEADER_NAME))
        # Переходим в "мои объявления"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located
                                       (MainPageLocators.AVATAR_USER_ICON)).click()
        element = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MyProfile.MY_CREATED_AD))
        driver.execute_script("arguments[0].scrollIntoView();", driver.find_element(*MyProfile.MY_ADS_HEADER))
        assert element.get_attribute('textContent') == 'Nintendo Switch'