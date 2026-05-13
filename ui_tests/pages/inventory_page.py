from selenium.webdriver.common.by import By
from ui_tests.pages.base_page import BasePage


class InventoryPage(BasePage):
    """
    Page Object for /inventory.html — the product listing page.
    All locators use XPath.
    """

    URL_PATH = "/inventory.html"

    # ── Locators (XPath) ────────────────────────────────────────
    PAGE_TITLE      = (By.XPATH, "//span[@class='title']")
    INVENTORY_ITEMS = (By.XPATH, "//div[@class='inventory_item']")

    ITEM_NAMES = (By.XPATH, "//div[contains(@class,'inventory_item_name')]")
    CART_ICON       = (By.XPATH, "//a[@class='shopping_cart_link']")
    CART_BADGE      = (By.XPATH, "//span[@class='shopping_cart_badge']")

    def _add_to_cart_xpath(self, item_name: str):
        """XPath for the Add-to-Cart button of a specific product by name."""
        slug = item_name.lower().replace(" ", "-")
        return (By.XPATH, f"//button[@data-test='add-to-cart-{slug}']")

    def _remove_xpath(self, item_name: str):
        slug = item_name.lower().replace(" ", "-")
        return (By.XPATH, f"//button[@data-test='remove-{slug}']")

    # ── Actions ─────────────────────────────────────────────────

    def navigate(self):
        print("\n[INVENTORY PAGE] Navigating to inventory page")
        self.open(self.URL_PATH)
        self.take_screenshot("inventory_page_loaded")

    def get_page_title(self):
        title = self.get_text(self.PAGE_TITLE)
        print(f"[INVENTORY PAGE] Page title: '{title}'")
        return title

    def get_all_product_names(self):
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        names = [el.text for el in elements]
        print(f"[INVENTORY PAGE] Products found: {names}")
        return names

    def get_product_count(self):
        count = len(self.driver.find_elements(*self.INVENTORY_ITEMS))
        print(f"[INVENTORY PAGE] Total products on page: {count}")
        return count

    def add_product_to_cart(self, item_name: str):
        print(f"[INVENTORY PAGE] Adding to cart: '{item_name}'")
        self.click(self._add_to_cart_xpath(item_name))
        self.take_screenshot(f"added_{item_name.replace(' ', '_').lower()}_to_cart")

    def remove_product_from_cart(self, item_name: str):
        print(f"[INVENTORY PAGE] Removing from cart: '{item_name}'")
        self.click(self._remove_xpath(item_name))

    def get_cart_item_count(self):
        """
        FIXED: Bypasses standard waiting blocks by leveraging structural DOM 
        element counts. If elements == 0, returns 0 cleanly without throwing timeouts.
        """
        try:
            elements = self.driver.find_elements(*self.CART_BADGE)
            if not elements:
                print("[INVENTORY PAGE] Cart badge element not present in DOM — count is 0")
                return 0
            
            count = int(elements[0].text.strip())
            print(f"[INVENTORY PAGE] Cart badge count: {count}")
            return count
        except Exception as e:
            print(f"[INVENTORY PAGE] Exception while reading badge: {e} — defaulting count to 0")
            return 0

    def go_to_cart(self):
        print("[INVENTORY PAGE] Clicking cart icon to go to cart")
        self.click(self.CART_ICON)
