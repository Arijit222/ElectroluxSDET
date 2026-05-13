from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from ui_tests.pages.base_page import BasePage


class CartPage(BasePage):
    """
    Page Object for /cart.html — shopping cart.
    All locators use XPath.
    """

    URL_PATH = "/cart.html"

    # ── Locators (XPath) ────────────────────────────────────────
    PAGE_TITLE       = (By.XPATH, "//span[@class='title']")
    CART_ITEMS       = (By.XPATH, "//div[@class='cart_item']")
    ITEM_NAMES       = (By.XPATH, "//div[@class='cart_item']//div[@class='inventory_item_name']")
    CHECKOUT_BUTTON  = (By.XPATH, "//button[@data-test='checkout']")
    CONTINUE_SHOPPING = (By.XPATH, "//button[@data-test='continue-shopping']")

    # ── Actions ─────────────────────────────────────────────────

    def navigate(self):
        print("\n[CART PAGE] Navigating directly to cart page")
        self.open(self.URL_PATH)
        self.wait_for_cart_page()

    def wait_for_cart_page(self):
        """
        FIXED: Validates the URL transition first to avoid catching the title element 
        of the preceding page, and switches to visibility validation.
        """
        print("[CART PAGE] Waiting for cart page to load...")
        self.wait.until(EC.url_contains(self.URL_PATH))
        self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE))
        
        print("[CART PAGE] Cart page loaded successfully")
        self.take_screenshot("cart_page_loaded")

    def get_page_title(self):
        self.wait_for_cart_page()
        title = self.get_text(self.PAGE_TITLE)
        print(f"[CART PAGE] Page title: '{title}'")
        return title

    def get_cart_item_names(self):
        self.wait_for_cart_page()
        self.wait.until(EC.presence_of_all_elements_located(self.ITEM_NAMES))
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        names = [el.text for el in elements]
        print(f"[CART PAGE] Items in cart: {names}")
        return names

    def get_cart_item_count(self):
        self.wait_for_cart_page()
        count = len(self.driver.find_elements(*self.CART_ITEMS))
        print(f"[CART PAGE] Number of items in cart: {count}")
        return count

    def click_checkout(self):
        self.wait_for_cart_page()
        print("[CART PAGE] Clicking Checkout button")
        self.click(self.CHECKOUT_BUTTON)

    def click_continue_shopping(self):
        self.wait_for_cart_page()
        print("[CART PAGE] Clicking Continue Shopping")
        self.click(self.CONTINUE_SHOPPING)
