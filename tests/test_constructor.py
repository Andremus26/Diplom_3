import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.feature("Конструктор")
class TestConstructor:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed()
        assert order_feed_page.is_visible(order_feed_page.FEED_TITLE)

        main_page.click_constructor()
        assert main_page.is_visible(main_page.ORDER_BUTTON)

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed()
        assert order_feed_page.is_visible(order_feed_page.FEED_TITLE)

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    def test_ingredient_popup_appears(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()
        assert main_page.is_modal_visible()

    @allure.title("Закрытие окна ингредиента по крестику")
    def test_close_ingredient_popup(self, driver):
        main_page = MainPage(driver)

        main_page.click_ingredient()
        assert main_page.is_modal_visible()

        main_page.close_modal()
        assert not main_page.is_modal_visible()

    @allure.title("Счётчик ингредиента увеличивается при добавлении")
    def test_add_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)

        initial_count = main_page.get_ingredient_counter_value()
        main_page.add_ingredient_to_order()

        main_page.wait.until(lambda d: main_page.get_ingredient_counter_value() == initial_count + 1)
        new_count = main_page.get_ingredient_counter_value()
        assert new_count == initial_count + 1