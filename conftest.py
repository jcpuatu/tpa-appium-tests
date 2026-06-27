import pytest
from appium import webdriver
from appium.options.android.uiautomator2.base import UiAutomator2Options

@pytest.fixture(scope="session")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.app_package = "com.sunmipaybdo.debug"
    options.app_activity = "com.zoontek.rnbootsplash.RNBootSplashActivity"
    options.no_reset = True

    driver = webdriver.Remote("http://localhost:4723", options=options)
    yield driver
    driver.quit()
