from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    dashboard_header = (By.XPATH, "//h5[normalize-space()='Dashboard']")
    username = (By.XPATH, "//p[contains(@class,'body1')]")
    role = (By.XPATH, "//p[contains(@class,'body2')]")

    def is_loaded(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.dashboard_header)
        ).is_displayed()

    def get_username(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.username)
        ).text.strip()

    def get_role(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.role)
        ).text.strip()