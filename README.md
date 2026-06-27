# TPA Payment Terminal — Appium Test Suite

Automated end-to-end test suite for the TPA (Third-Party Acquirer) payment application running on a **Sunmi P2 Android payment terminal**. Tests validate real financial transaction flows on physical hardware using Appium and Python.

---

## What This Tests

| Test File | Coverage |
|-----------|----------|
| `test_launch.py` | App launch, splash screen navigation, initial acknowledgement flow, operator name entry |
| `test_card_sale.py` | End-to-end card sale transaction loop — amount entry, card processing, approval, e-receipt, and return to idle |

### Transaction Flow Validated
```
Splash Screen → Home Screen → Card Sale → Amount Entry → Card Processing → Approval → E-Receipt → Return to Idle
```
The card sale test runs this full flow **15 consecutive times** to validate transaction stability and screen state consistency across repeated cycles.

---

## Tech Stack

| Tool | Version |
|------|---------|
| Python | 3.13 |
| Appium Python Client | 5.3.1 |
| pytest | latest |
| Appium Server | latest (UIAutomator2 driver) |
| Device | Sunmi P2 (real Android hardware, USB) |

---

## Prerequisites

1. **ADB** installed and device connected via USB
2. **Appium** installed globally: `npm install -g appium`
3. **UIAutomator2 driver** installed: `appium driver install uiautomator2`
4. **Python dependencies** installed: `pip install -r requirements.txt`
5. TPA app (`com.sunmipaybdo.debug`) installed on the device

Verify device connection:
```powershell
adb devices
```

---

## How to Run

**Step 1 — Start Appium server (keep this terminal open)**
```powershell
appium
```

**Step 2 — Run the full test suite**
```powershell
cd "C:\Claude Apps\appium tests\tpa"
pytest tests/ -v
```

**Run a specific test file:**
```powershell
pytest tests/test_launch.py -v
pytest tests/test_card_sale.py -v
```

---

## App Details

| Item | Value |
|------|-------|
| Package | `com.sunmipaybdo.debug` |
| Launch Activity | `com.zoontek.rnbootsplash.RNBootSplashActivity` |
| APK | `sunmipaybdo-v0.33.7-10-tpa-aio-52-debug.apk` |

---

## Project Structure

```
tpa/
├── README.md
├── conftest.py          — Appium session fixture (shared across all tests)
├── requirements.txt     — Python dependencies
└── tests/
    ├── test_launch.py   — App launch and onboarding flow tests
    └── test_card_sale.py — Card sale transaction loop test
```

---

## Notes

- Tests run on a **real physical device**, not an emulator — results reflect actual hardware behavior
- Session fixture uses `no_reset=True` to preserve app state between test runs
- `WebDriverWait` with up to 60s timeout accounts for real card processing latency
- Locators use XPath with `@bounds` coordinates mapped to the Sunmi P2 screen resolution (720×1440)
