from selenium.webdriver.common.by import By

class AuthorisationModalWindowLocators:
    HEADER_OF_MODAL_AUTHORISATION_WINDOW = By.XPATH, ("// h1[contains(text(),"
                                                      " 'Чтобы разместить объявление, авторизуйтесь')]")
    MODAL_AUTHORISATION_WINDOW = By.XPATH, "//form[contains(@class, 'popUp_shell__')]"
    NOT_ACCOUNT_BUTTON = By.XPATH, "//button[text()='Нет аккаунта']"

class RegisteredModalWindowLocators:
    CREATE_ACCOUNT_BUTTON = By.XPATH, "//button[text()='Создать аккаунт']"
    EMAIL_INPUT = By.XPATH, "//input[@name='email']"
    PASSWORD_INPUT = By.XPATH, "//input[@name='password']"
    REPEAT_PASSWORD_INPUT = By.XPATH, "//input[@name='submitPassword']"
    ERROR_INPUT = By.XPATH, "//span[@class='input_span__yWPqB']"
    INPUT_ERROR = By.XPATH, ("//div[contains(@class, 'input_inputError__')]//input[@name='email' or @name='password'"
                             " or @name='submitPassword']")
    ENTER_INPUT = By.XPATH, "//button[text()='Войти']"

class MainPageLocators:
    LOGIN_BUTTON = By.XPATH, "//button[text()='Вход и регистрация']"
    PLACE_AN_AD_BUTTON = By.XPATH, "//button[contains(@class, 'buttonPrimary') and text()='Разместить объявление']"
    AVATAR_USER_ICON = By.XPATH, "//button[contains(@class, 'circleSmall')]"
    USER_NAME = By.XPATH, "//h3[@class='profileText name']"
    HOME_PAGE = By.XPATH, "//div[@class='homePage_homepageStyle__WP-Y1']"
    EXIT_INPUT = By.XPATH, "//button[text()='Выйти']"
    USER_DATA = By.XPATH, "//div[@class='flexRow']"

class NewADLocators:
    HEADER_NAME = By.XPATH, "//h1[text()='Новое объявление']"
    NAME_INPUT = By.XPATH, "//input[@name='name' and @placeholder='Название']"
    DROP_DOWN_MENU_CATEGORY = By.XPATH, ("//*[@name='category']/following::button[contains(@class,"
                                         " 'dropDownMenu_arrowDown')]")
    CATEGORY_TECHNOLOGY = By.XPATH, "//span[text()='Технологии']"
    RADIO_BUTTON_USED = By.XPATH, "//div[@class='radioUnput_inputRegular__FbVbr']"
    DROP_DOWN_MENU_CITY = By.XPATH, "//*[@name='city']/following::button[contains(@class, 'dropDownMenu_arrowDown')]"
    CITY = By.XPATH, "//span[text()='Новосибирск']"
    TEXT_AREA = By.XPATH, "//textarea[@placeholder='Описание товара']"
    COST = By.XPATH, "//input[@placeholder='Стоимость']"
    TO_PUBLISH_BUTTON = By.XPATH, "//button[contains(text(), 'Опубликовать')]"

class MyProfileLocators:
    MY_ADS_HEADER = By.XPATH, "//div[contains(@class, 'profilePage_listningBlock__Fi6E5')]//h1[text()='Мои объявления']"
    MY_CREATED_AD = By.XPATH, "//h2[text()='Nintendo Switch']"