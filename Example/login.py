from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_argument("--incognito")

devURL = "https://devadmin.pearmed.ai/pages/login/"
# dev2URL = "https://dev2.pearmed.co/pages/login/"
# Staging = 

driver = webdriver.Chrome(options=options)
driver.maximize_window()
driver.get(devURL)

print(driver.title)

userEmail = "admin.pearmed@yopmail.com"
userpassword = "hello@123"

def login(userEmail,userpassword):
    wait = WebDriverWait(driver, 10)

    email_input = wait.until(
        EC.presence_of_element_located((By.ID, "email"))
    )
    password_input = wait.until(
        EC.presence_of_element_located((By.ID, "auth-login-password"))
    )

    email_input.send_keys(userEmail)
    password_input.send_keys(userpassword)

    # password_input.send_keys(Keys.RETURN)

    login_btn = driver.find_element(By.XPATH, "//button[@type='button' and text()='Login']")
    login_btn.click()

    # Assertion
    dashboard_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h5[normalize-space()='Dashboard']"))
    )

    assert dashboard_header.is_displayed(), "Login failed - Dashboard not found"
    
    userName = wait.until(
        EC.visibility_of_element_located((
           By.XPATH,
           "//p[contains(@class,'MuiTypography-body1') and following-sibling::p]"
      ))
    ).text

    print("Logged in user:", userName)
    
    userRole = wait.until(
        EC.visibility_of_element_located((
           By.XPATH,
           "//p[contains(@class,'MuiTypography-body2')]"
      ))
    ).text
    print("User Role: ", userRole)

login(userEmail, userpassword)

driver.quit()