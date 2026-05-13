import os
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "reports", "screenshots")


class BasePage:
    """
    Base class for all Page Objects.
    Holds the driver, common wait/interaction helpers,
    print logging, and screenshot capture.
    """

    BASE_URL = "https://www.saucedemo.com"
    DEFAULT_TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    # ── Navigation ──────────────────────────────────────────────

    def open(self, path=""):
        url = f"{self.BASE_URL}{path}"
        print(f"\n[NAV] Opening URL: {url}")
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    # ── Element interactions ─────────────────────────────────────

    def find(self, locator):
        """Wait until element is present, then return it."""
        print(f"[FIND] Waiting for element: {locator[1]}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator):
        """Wait until element is clickable, then return it."""
        print(f"[WAIT] Waiting for clickable: {locator[1]}")
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator):
        element = self.find_clickable(locator)
        print(f"[CLICK] Clicking element: {locator[1]}")
        element.click()

    def type_text(self, locator, text):
        print(f"[TYPE] Typing '{text}' into: {locator[1]}")
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        text = self.find(locator).text
        print(f"[TEXT] Got text '{text}' from: {locator[1]}")
        return text

    def is_displayed(self, locator):
        try:
            result = self.find(locator).is_displayed()
            print(f"[CHECK] Element '{locator[1]}' displayed: {result}")
            return result
        except Exception:
            print(f"[CHECK] Element '{locator[1]}' not found — returning False")
            return False

    # ── Screenshot ───────────────────────────────────────────────

    def take_screenshot(self, name="screenshot"):
        """
        Save a screenshot to reports/screenshots/.
        Filename includes the name + timestamp so files never overwrite each other.
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)
        self.driver.save_screenshot(filepath)
        print(f"[SCREENSHOT] Saved: {filepath}")
        return filepath
