import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
#from login_page import LoginPage
# from dashboard_page import DashboardPage
from Pages.login_page import LoginPage
from Pages.dashboard_page import DashboardPage
from config import *

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--incognito")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(BASE_URL)

    yield driver
    driver.quit()


def test_login(driver):
    login_page = LoginPage(driver)
    dashboard = DashboardPage(driver)

    # login_page.login(
    #     "admin.pearmed@yopmail.com",
    #     "hello@123"
    # )
    login_page.login(
        CREDS["email"],
        CREDS["password"]
    )

    assert dashboard.is_loaded()

    print("User:", dashboard.get_username())
    print("Role:", dashboard.get_role())

def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.login("wrong@email.com", "wrongpass")

    assert login_page.is_error_displayed()

def test_empty_login(driver):
    login_page = LoginPage(driver)
    login_page.login("","")

    assert login_page.is_error_displayed()
    