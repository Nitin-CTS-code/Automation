from selenium.webdriver.support.ui import WebDriverWait
# from selenium import webdriver
from login_page import LoginPage

# driver = webdriver.Chrome()

class subAdmin:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        login_page = LoginPage(driver)
        login_page.login("user", "pass")
    
