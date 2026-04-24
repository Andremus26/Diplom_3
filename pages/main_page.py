from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента заказов']")

    # Первый ингредиент (булка)
    INGREDIENT = (By.XPATH, "(//div[contains(@class, 'BurgerIngredient_ingredient__')])[1]")
    # Кнопка "Добавить" у первого ингредиента
    INGREDIENT_ADD_BUTTON = (By.XPATH, "(//button[text()='Добавить'])[1]")
    # Счётчик ингредиента
    INGREDIENT_COUNTER = (By.XPATH, "(//div[contains(@class, 'counter_counter__')])[1]")

    # Модальное окно
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    # Кнопка оформления заказа
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    # Номер заказа в модалке после оформления
    ORDER_NUMBER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]//h2[contains(text(), 'идентификатор')]/following-sibling::div")

    def click_constructor(self):
        self.click(self.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.click(self.ORDER_FEED_BUTTON)

    def click_ingredient(self):
        self.click(self.INGREDIENT)

    def is_modal_visible(self):
        return self.is_visible(self.MODAL)

    def close_modal(self):
        self.click(self.MODAL_CLOSE_BUTTON)

    def get_ingredient_counter_value(self):
        text = self.get_text(self.INGREDIENT_COUNTER)
        return int(text) if text.isdigit() else 0

    def add_ingredient_to_order(self):
        self.click(self.INGREDIENT_ADD_BUTTON)

    def click_order_button(self):
        self.click(self.ORDER_BUTTON)

    def get_order_number_from_modal(self):
        # Ждём появления номера заказа в модальном окне
        self.wait.until(lambda d: self.get_text(self.ORDER_NUMBER_MODAL).isdigit())
        return self.get_text(self.ORDER_NUMBER_MODAL)

    def is_order_modal_displayed(self):
        return self.is_visible(self.ORDER_NUMBER_MODAL)