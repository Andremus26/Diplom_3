import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается после заказа")
    def test_total_order_counter_increases(self, driver, logged_in_user):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed()
        total_before = order_feed_page.get_total_order_count()

        main_page.click_constructor()
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()

        main_page.click_order_feed()
        total_after = order_feed_page.get_total_order_count()
        assert total_after > total_before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после заказа")
    def test_today_order_counter_increases(self, driver, logged_in_user):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed()
        today_before = order_feed_page.get_today_order_count()

        main_page.click_constructor()
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()

        main_page.click_order_feed()
        today_after = order_feed_page.get_today_order_count()
        assert today_after > today_before

    @allure.title("Номер заказа появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, driver, logged_in_user):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_modal()

        main_page.click_order_feed()
        assert order_feed_page.is_order_number_in_progress(order_number)