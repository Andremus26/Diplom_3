from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class OrderFeedPage(BasePage):
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")

    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list')]/li[contains(@class, 'text')]/a")

    def get_total_order_count(self):
        text = self.get_text(self.TOTAL_COUNTER)
        return int(text) if text.isdigit() else 0

    def get_today_order_count(self):
        text = self.get_text(self.TODAY_COUNTER)
        return int(text) if text.isdigit() else 0

    def get_orders_in_progress_numbers(self):
        elements = self.find_elements(self.ORDERS_IN_PROGRESS)
        numbers = [el.text for el in elements if el.text.isdigit()]
        return numbers

    def is_order_number_in_progress(self, order_number):
        # Ожидаем появления заказа в разделе "В работе" (до 15 секунд)
        self.wait.until(lambda d: order_number in self.get_orders_in_progress_numbers())
        return order_number in self.get_orders_in_progress_numbers()