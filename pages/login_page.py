from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")

    def click_login_button_main(self):
        self.click(self.LOGIN_BUTTON_MAIN)

    def login(self, email, password):
        self.find_element(self.EMAIL_INPUT).send_keys(email)
        self.find_element(self.PASSWORD_INPUT).send_keys(password)
        self.click(self.LOGIN_SUBMIT_BUTTON)
        # Ожидаем перехода на главную
        self.wait.until(lambda d: d.current_url == "https://stellarburgers.education-services.ru/")