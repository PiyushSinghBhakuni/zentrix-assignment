from selenium import webdriver
from selenium.webdriver.common.by import By
import random
import string
import time

def random_string(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

driver = webdriver.Chrome()
driver.get("http://da.adlynk.in:8000/login")

time.sleep(2)  # let page fully load

email = f"{random_string()}@example.com"
password = random_string(10)

# email field's name attribute is "email_address" (its id is "email")
email_field = driver.find_element(By.NAME, "email_address")
password_field = driver.find_element(By.NAME, "password")

email_field.send_keys(email)
password_field.send_keys(password)

time.sleep(2)  # pause to visually confirm before exit

driver.quit()