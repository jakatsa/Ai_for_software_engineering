"""
Week 4 Assignment - Part 2: Practical Implementation
Task 2: Automated Testing with AI
Author: [Your Name]
Objective:
    Automate login tests (valid & invalid credentials) using Selenium
    and demonstrate how AI enhances automated testing coverage.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.options import Options
import time


# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------
URL = "https://practicetestautomation.com/practice-test-login/"
VALID_USERNAME = "student"
VALID_PASSWORD = "Password123"
INVALID_USERNAME = "wronguser"
INVALID_PASSWORD = "wrongpass"


# ---------------------------------------------------------
# SETUP CHROME DRIVER (Headless mode)
# ---------------------------------------------------------
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--remote-debugging-port=9222")

driver = webdriver.Chrome(options=chrome_options)


# ---------------------------------------------------------
# FUNCTION: LOGIN TEST
# ---------------------------------------------------------
def login_test(username: str, password: str) -> bool:
    """
    Automates login attempts and checks for success.
    Returns True for successful login, False otherwise.
    """
    driver.get(URL)
    time.sleep(1)

    # Locate and interact with elements
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    # Check if login succeeded
    try:
        driver.find_element(By.XPATH, "//h1[contains(text(),'Logged In Successfully')]")
        return True
    except NoSuchElementException:
        return False


# ---------------------------------------------------------
# RUN TEST CASES
# ---------------------------------------------------------
results = {
    "Valid Credentials": login_test(VALID_USERNAME, VALID_PASSWORD),
    "Invalid Credentials": not login_test(INVALID_USERNAME, INVALID_PASSWORD),
}


# ---------------------------------------------------------
# OUTPUT RESULTS
# ---------------------------------------------------------
print("\n========= TEST RESULTS =========")
for case, outcome in results.items():
    print(f"{case}: {'✅ PASS' if outcome else '❌ FAIL'}")

# Cleanup
driver.quit()
print("================================")
print("Automated testing completed successfully.")
