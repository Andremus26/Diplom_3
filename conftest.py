import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from faker import Faker
from pages.register_page import RegisterPage
from pages.login_page import LoginPage

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    elif browser == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
    else:
        raise ValueError(f"Unsupported browser: {browser}")
    driver.maximize_window()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def registered_user(driver):
    """Регистрирует нового пользователя через UI, возвращает его данные"""
    fake = Faker()
    user_data = {
        "name": fake.first_name(),
        "email": fake.email(),
        "password": fake.password(length=8)
    }
    register_page = RegisterPage(driver)
    register_page.register(user_data["name"], user_data["email"], user_data["password"])
    # После регистрации сайт перенаправляет на главную, пользователь уже авторизован
    return user_data

@pytest.fixture(scope="function")
def logged_in_user(driver, registered_user):
    """Выполняет логин (на случай если сессия сброшена) и возвращает данные пользователя"""
    # Если после регистрации не залогинились, логинимся явно
    login_page = LoginPage(driver)
    login_page.click_login_button_main()
    login_page.login(registered_user["email"], registered_user["password"])
    return registered_user