from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):
    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

    def register(self, name, email, password):
        self.find_element(self.NAME_INPUT).send_keys(name)
        self.find_element(self.EMAIL_INPUT).send_keys(email)
        self.find_element(self.PASSWORD_INPUT).send_keys(password)
        self.click(self.REGISTER_BUTTON)
        # Ожидаем перехода на главную страницу
        self.wait.until(lambda d: d.current_url == "https://stellarburgers.education-services.ru/")