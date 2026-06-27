import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

LOOP_COUNT = 15  # change this to run more or fewer transactions


def test_card_sale_loop(driver):
    wait = WebDriverWait(driver, 60)  # 60s timeout accounts for real card processing latency

    for i in range(LOOP_COUNT):
        print(f"\n--- Card Sale {i + 1} of {LOOP_COUNT} ---")

        # bounds='[10,1080][710,1176]' uniquely identifies the splash screen on Sunmi P2
        wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[10,1080][710,1176]']")))
        time.sleep(1)  # let splash settle before tapping
        for _ in range(3):
            driver.find_element("xpath", "//android.view.ViewGroup[@bounds='[0,48][720,1440]']").click()
            time.sleep(0.5)
        print("Splash tapped. Waiting for home screen...")

        card_sale = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[36,526][344,726]']")))
        card_sale.click()
        print("Card sale tapped.")

        keypad_1 = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[28,538][188,750]']")))
        keypad_1.click()
        print("Amount entered.")

        ok_button = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[532,978][692,1410]']")))
        ok_button.click()
        print("OK tapped. Waiting for card processing...")

        wait.until(EC.presence_of_element_located((By.XPATH, "//android.widget.TextView[@text='Tap to continue']")))
        time.sleep(1)  # let approval screen settle before tapping
        driver.find_element("xpath", "//android.widget.TextView[@text='Tap to continue']/..").click()
        print("Transaction approved. Tapped to proceed.")

        done = wait.until(EC.presence_of_element_located((By.XPATH, "//android.view.ViewGroup[@bounds='[368,1304][684,1400]']")))
        done.click()
        print("Done tapped. Waiting for splash screen...")

        print(f"Loop {i + 1} complete.")

    print(f"\nAll {LOOP_COUNT} card sale transactions completed.")
