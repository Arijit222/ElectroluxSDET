from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from ui_tests.pages.base_page import BasePage


class CheckoutPage(BasePage):
    """
    Page Object covering both checkout steps and the confirmation page.
    All locators use XPath.

    Step One  (/checkout-step-one.html)  — customer information form
    Step Two  (/checkout-step-two.html)  — order summary
    Complete  (/checkout-complete.html)  — confirmation
    """

    # ── Locators — Step One (XPath) ─────────────────────────────
    FIRST_NAME      = (By.XPATH, "//input[@id='first-name']")
    LAST_NAME       = (By.XPATH, "//input[@id='last-name']")
    POSTAL_CODE     = (By.XPATH, "//input[@id='postal-code']")
    CONTINUE_BUTTON = (By.XPATH, "//input[@id='continue']")
    ERROR_MESSAGE   = (By.XPATH, "//*[@data-test='error']")

    # ── Locators — Step Two (XPath) ─────────────────────────────
    FINISH_BUTTON   = (By.XPATH, "//button[@id='finish']")
    SUMMARY_TOTAL   = (By.XPATH, "//div[@class='summary_total_label']")
    ITEM_TOTAL      = (By.XPATH, "//div[@class='summary_subtotal_label']")

    # ── Locators — Complete (XPath) ─────────────────────────────
    CONFIRMATION_HEADER = (By.XPATH, "//h2[@class='complete-header']")
    BACK_HOME_BUTTON    = (By.XPATH, "//button[@id='back-to-products']")

    # ── Sync Guards ─────────────────────────────────────────────

    def wait_for_step_one(self):
        """Enforce framework sync before writing to form fields."""
        print("[CHECKOUT PAGE] Synchronizing on Checkout Step One...")
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME))

    def wait_for_step_two(self):
        """Enforce framework sync before reading totals or finishing order."""
        print("[CHECKOUT PAGE] Synchronizing on Checkout Step Two...")
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
        self.wait.until(EC.visibility_of_element_located(self.FINISH_BUTTON))

    def wait_for_complete_page(self):
        """Enforce framework sync before validating final confirmation screen."""
        print("[CHECKOUT PAGE] Synchronizing on Checkout Complete...")
        self.wait.until(EC.url_contains("/checkout-complete.html"))
        self.wait.until(EC.visibility_of_element_located(self.CONFIRMATION_HEADER))

    # ── Step One Actions ────────────────────────────────────────

    def fill_customer_info(self, first_name, last_name, postal_code):
        # FIXED: Wait for page controls to load completely
        self.wait_for_step_one()
        print(f"\n[CHECKOUT PAGE] Filling customer info — {first_name} {last_name}, {postal_code}")
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        self.take_screenshot("checkout_step_one_filled")

    def click_continue(self):
        self.wait_for_step_one()
        print("[CHECKOUT PAGE] Clicking Continue")
        self.click(self.CONTINUE_BUTTON)

    def get_error_message(self):
        # FIXED: Ensure the element is visible before extracting text properties
        self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        msg = self.get_text(self.ERROR_MESSAGE)
        print(f"[CHECKOUT PAGE] Validation error: '{msg}'")
        self.take_screenshot("checkout_validation_error")
        return msg

    def is_error_displayed(self):
        # FIXED: Replaces raw check with immediate short-timeout DOM evaluation
        try:
            elements = self.driver.find_elements(*self.ERROR_MESSAGE)
            if not elements:
                return False
            result = elements[0].is_displayed()
            print(f"[CHECKOUT PAGE] Error visible: {result}")
            return result
        except Exception:
            return False
        

    def click_finish(self):
        self.wait_for_step_two()
        print("[CHECKOUT PAGE] Clicking Finish — placing order")
        self.take_screenshot("checkout_step_two_summary")
        self.click(self.FINISH_BUTTON)

    def get_total_price_text(self):
        self.wait_for_step_two()
        total = self.get_text(self.SUMMARY_TOTAL)
        print(f"[CHECKOUT PAGE] Order total: '{total}'")
        return total

    def get_item_total_text(self):
        self.wait_for_step_two()
        subtotal = self.get_text(self.ITEM_TOTAL)
        print(f"[CHECKOUT PAGE] Item subtotal: '{subtotal}'")
        return subtotal

    def get_confirmation_header(self):
        self.wait_for_complete_page()
        header = self.get_text(self.CONFIRMATION_HEADER)
        print(f"[CHECKOUT PAGE] Confirmation header: '{header}'")
        self.take_screenshot("checkout_order_confirmed")
        return header

    def click_back_home(self):
        self.wait_for_complete_page()
        print("[CHECKOUT PAGE] Clicking Back to Products")
        self.click(self.BACK_HOME_BUTTON)
