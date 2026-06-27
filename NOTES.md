# Appium Testing Notes
> Reference guide for TPA app automation testing

---

## Project Info

| Item | Value |
|------|-------|
| App | TPA (sunmipaybdo) |
| APK | `sunmipaybdo-v0.33.7-10-tpa-aio-52-debug.apk` |
| Package | `com.sunmipaybdo.debug` |
| Launch Activity | `com.zoontek.rnbootsplash.RNBootSplashActivity` |
| Device | Real Android device (USB) |
| Appium Python Client | v5.3.1 |

---

## Project Structure

```
tpa/
├── NOTES.md                  ← this file
├── conftest.py               ← Appium session setup (runs before all tests)
├── requirements.txt          ← Python dependencies
└── tests/
    └── test_launch.py        ← tests go here
```

---

## Setup Checklist

- [x] ADB installed and device connected
- [x] Python installed (3.13)
- [x] Appium installed (`npm install -g appium`)
- [x] UIAutomator2 driver installed (`appium driver install uiautomator2`)
- [x] Appium Python Client installed (`pip install Appium-Python-Client pytest`)
- [x] Appium Inspector installed (GUI tool for inspecting elements)

---

## How to Run Tests

**Step 1 — Start Appium server (keep this window open)**
```powershell
appium
```

**Step 2 — Run tests in a separate window**
```powershell
cd "c:\Claude Apps\appium tests\tpa"
pytest tests/ -v
```

---

## conftest.py (Session Setup)

```python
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
```

- `scope="session"` — app opens once, shared across all tests
- `no_reset = True` — don't reinstall or clear data before tests
- `yield driver` — passes the driver to each test, then quits after all tests finish

---

## Writing Tests

### File naming rule
Test files must be named `test_*.py` (e.g. `test_login.py`).  
Test functions must start with `test_` (e.g. `def test_login(driver):`).

### Basic test structure
```python
import time

def test_something(driver):
    time.sleep(3)  # wait for screen to load
    element = driver.find_element("id", "com.sunmipaybdo.debug:id/some_element")
    assert element.is_displayed()
```

---

## Finding Elements (Locators)

### Method 1 — Appium Inspector (GUI)
1. Start Appium server: `appium`
2. Open Appium Inspector
3. Set server: `127.0.0.1:4723`
4. Add capabilities (see Project Info above)
5. Click **Start Session**
6. Click any element on the screenshot to see its locator details

### Method 2 — ADB Dump (no extra tool needed)
```powershell
adb shell uiautomator dump /sdcard/ui.xml
adb pull /sdcard/ui.xml "c:\Claude Apps\appium tests\tpa\ui.xml"
```
Open `ui.xml` and look for `resource-id`, `text`, or `content-desc`.

---

## Locator Types

| Type | When to use | Example |
|------|-------------|---------|
| `id` | Best option — use when element has a resource-id | `"com.sunmipaybdo.debug:id/login_button"` |
| `accessibility id` | Use when element has content-desc | `"Login"` |
| `xpath` | Fallback — slower but flexible | `"//android.widget.Button[@text='Login']"` |

### Code examples
```python
# By resource-id (most reliable)
driver.find_element("id", "com.sunmipaybdo.debug:id/login_button")

# By accessibility label
driver.find_element("accessibility id", "Login")

# By text (XPath)
driver.find_element("xpath", "//android.widget.Button[@text='Login']")

# By class and text
driver.find_element("xpath", "//android.widget.TextView[@text='Welcome']")
```

---

## Common Actions

```python
element.click()                        # tap a button
element.send_keys("hello")             # type text into a field
element.clear()                        # clear a text field
element.text                           # read the text of an element
element.is_displayed()                 # check if element is visible
element.is_enabled()                   # check if element is enabled

driver.current_activity                # get the current screen/activity name
driver.back()                          # press the Android back button
driver.find_elements("id", "...")      # find multiple elements (returns list)
```

---

## Common Assertions

```python
assert element.is_displayed()                  # element is visible
assert element.text == "Expected Text"         # element has correct text
assert "home" in driver.current_activity       # on the right screen
assert len(driver.find_elements("id", "...")) > 0  # element exists
```

---

## Useful ADB Commands

```powershell
adb devices                            # list connected devices
adb install path\to\app.apk            # install APK
adb shell pm list packages             # list all installed packages
adb shell pm list packages | Select-String "sunmi"  # filter by name
adb shell uiautomator dump /sdcard/ui.xml  # dump current screen UI
adb pull /sdcard/ui.xml "c:\path\ui.xml"  # copy dump to PC
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `0 items collected` | Test file not named `test_*.py` or function not named `test_*` |
| `ImportError: cannot import name 'UiAutomator2Options' from 'appium.options'` | Use full path: `from appium.options.android.uiautomator2.base import UiAutomator2Options` |
| `ConnectionRefusedError` | Appium server not running — run `appium` first |
| `App not found` | Wrong package name or app not installed on device |
| `Element not found` | Wrong locator, or element not yet on screen — add `time.sleep()` |
| `unauthorized` in `adb devices` | Enable USB debugging on phone and accept the trust prompt |
