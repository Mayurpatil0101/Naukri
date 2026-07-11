from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("NAUKRI_EMAIL")
PASSWORD = os.getenv("NAUKRI_PASSWORD")

# Resume path
RESUME_PATH = r"C:\Users\mayur\Documents\Mayur_Patil_ML.pdf"

# Start browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    # Open Naukri
    driver.get("https://www.naukri.com/")
    driver.maximize_window()

    # Login button
    login_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "login_Layer"))
    )
    login_btn.click()

    # Email
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='Enter your active Email ID / Username']")
        )
    ).send_keys(EMAIL)

    # Password
    driver.find_element(
        By.XPATH,
        "//input[@placeholder='Enter your password']"
    ).send_keys(PASSWORD)

    # Login
    driver.find_element(
        By.XPATH,
        "//button[text()='Login']"
    ).click()

    time.sleep(5)

    # Go to profile
    driver.get("https://www.naukri.com/mnjuser/profile")

    # Upload resume
    upload_input = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
    )

    upload_input.send_keys(RESUME_PATH)

    print("Resume uploaded successfully!")

    time.sleep(5)

finally:
    driver.quit()