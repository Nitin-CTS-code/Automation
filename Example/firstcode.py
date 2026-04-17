from selenium import webdriver

driver = webdriver.Chrome()

baseUrl = "https://www.google.com"
driver.get(baseUrl)
driver.quit()