from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser (make sure ChromeDriver is in PATH or use full path)
driver = webdriver.Chrome()

# Step 1: Open website
driver.get("https://www.saucedemo.com/")

# Step 2: Enter username & password
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Step 3: Click Login
driver.find_element(By.ID, "login-button").click()

# Step 4: Verify login success
if "inventory" in driver.current_url:
    print("✅ Login Test Passed")
else:
    print("❌ Login Test Failed")

time.sleep(3)
driver.quit()
