import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def test_app_launches(driver):
    wait = WebDriverWait(driver, 30)
    wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@clickable='true']")))
    assert driver.current_activity is not None
    print("App launched successfully. Current activity:", driver.current_activity)


def test_splash_screen(driver):
    wait = WebDriverWait(driver, 30)
    splash = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@clickable='true']")))
    for _ in range(3):
        splash.click()
        time.sleep(0.5)  # pause so the app registers each tap as a separate input
    print("Splash tapped 3 times. Current activity:", driver.current_activity)


def test_acknowledgement(driver):
    wait = WebDriverWait(driver, 15)

    ack_button = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[36,758][684,958]']")))
    ack_button.click()
    print("Tapped acknowledgement button. Current activity:", driver.current_activity)

    for _ in range(3):
        ok_button = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[380,1290][700,1440]']")))
        ok_button.click()
        print("Tapped OK button. Current activity:", driver.current_activity)


def test_enter_name(driver):
    wait = WebDriverWait(driver, 15)

    name_field = wait.until(EC.presence_of_element_located((By.XPATH, "//android.widget.EditText")))
    name_field.send_keys("justin")

    driver.hide_keyboard()

    ok_button = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[484,1300][716,1440]']")))
    ok_button.click()

    ok_button = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[376,1200][684,1400]']")))
    ok_button.click()

    print("Name entered. Current activity:", driver.current_activity)
