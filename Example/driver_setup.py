from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.google.com")

print(driver.title)

driver.quit()



'''
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def browser():
    try:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )
    except:
        print("Error")
    return driver

'''