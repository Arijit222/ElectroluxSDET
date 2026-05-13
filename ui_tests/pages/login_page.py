from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from ui_tests.pages.base_page import BasePage


class LoginPage(BasePage):
    """
   Login
    """

     # ── Locators (XPath) ────────────────────────────────────────
    USERNAME_INPUT = (By.XPATH, "//input[@id='user-name']")  # FIXED: Changed from By.開設 to By.XPATH
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON   = (By.XPATH, "//input[@id='login-button']")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")


    # ── Credentials ─────────────────────────────────────────────
    VALID_USERNAME  = "standard_user"
    VALID_PASSWORD  = "secret_sauce"
    LOCKED_USERNAME = "locked_out_user"

    # ── Actions ─────────────────────────────────────────────────

    def navigate(self):
        print("\n[LOGIN PAGE] Navigating to login page")
        self.open("/")
        self.wait.until(EC.visibility_of_element_located(self.LOGIN_BUTTON))
        self.take_screenshot("login_page_loaded")

    def enter_username(self, username):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))
        print(f"[LOGIN PAGE] Entering username: {username}")
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        print(f"[LOGIN PAGE] Entering password: {'*' * len(password)}")
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        print("[LOGIN PAGE] Clicking login button")
        self.click(self.LOGIN_BUTTON)

    def login(self, username=None, password=None):
        """Perform a sequential login flow directly without extra dialog checks."""
        _user = username or self.VALID_USERNAME
        _pass = password or self.VALID_PASSWORD
        print(f"\n[LOGIN PAGE] Attempting login with username: '{_user}'")
        
        self.navigate()
        self.enter_username(_user)
        self.enter_password(_pass)
        self.click_login()

    # ── Assertions ─────────────────────────────────────

    def get_error_message(self):
        self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        msg = self.get_text(self.ERROR_MESSAGE)
        print(f"[LOGIN PAGE] Error message displayed: '{msg}'")
        self.take_screenshot("login_error")
        return msg

    def is_error_displayed(self):
        try:
            elements = self.driver.find_elements(*self.ERROR_MESSAGE)
            result = len(elements) > 0 and elements[0].is_displayed()
            print(f"[LOGIN PAGE] Error visible: {result}")
            return result
        except Exception:
            print("[LOGIN PAGE] Error element not found — returning False")
            return False
