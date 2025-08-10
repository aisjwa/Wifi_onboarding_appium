from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time, os

file_url = 'file://' + os.path.abspath('webdemo/pages.html')
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get(file_url)
driver.find_element(By.ID, 'start').click()
time.sleep(1.2)  # wait for flow to complete
assert 'Success!' in driver.page_source
print('Web onboarding flow simulated successfully.')
driver.quit()
