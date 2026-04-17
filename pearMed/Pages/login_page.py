from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    email_input = (By.ID, "email")
    password_input = (By.ID, "auth-login-password")
    login_btn = (By.XPATH, "//button[normalize-space()='Login']")
    # error_msg =  (By.XPATH, "//div[contains(text(),'Invalid') or contains(text(),'error') or contains(text(),'Email does not exists)]")
    error_msg_invalidValues = (By.XPATH, "//div[@role='status' and contains(text(),'Email')]")
    error_msg_emptyValues = (By.XPATH,"//div[@role='status and contains(text(),'email)]")
    # print(error_msg2)

    def login(self, email, password):
        self.wait.until(EC.visibility_of_element_located(self.email_input)).send_keys(email)
        self.wait.until(EC.visibility_of_element_located(self.password_input)).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

    def is_error_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_msg_invalidValues)
        )
    def is_error_displayed(self):
        err_locators = [
            self.error_msg_emptyValues,
            self.error_msg_invalidValues
        ]
        for err in err_locators:
            try:
                element = EC.visibility_of_element_located(err)
                return element
            except TimeoutException:
                return TimeoutException
            
        return None