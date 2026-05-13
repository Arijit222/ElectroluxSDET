"""
UI Tests — End-to-End flow on www.saucedemo.com

Flow:
  Login → Product Listing → Add to Cart → Cart → Checkout → Confirmation

Positive: Purchase
Negative:  try to proceed through checkout without filling in required fields
"""
import pytest
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.inventory_page import InventoryPage
from ui_tests.pages.cart_page import CartPage
from ui_tests.pages.checkout_page import CheckoutPage


PRODUCT_NAME = "Sauce Labs Backpack"


@pytest.fixture
def logged_in(driver):
    """Reusable fixture: starts each test already logged in"""
    print("\n[FIXTURE] logged_in — performing login")
    LoginPage(driver).login()
    print("[FIXTURE] logged_in — login complete")
    return driver


class TestProductListing:
    """Tests for the inventory / product listing page."""

    @pytest.mark.positive
    @pytest.mark.ui
    def test_products_are_displayed(self, logged_in):
        print("\n[TEST] test_products_are_displayed — START")
        inventory = InventoryPage(logged_in)
        count = inventory.get_product_count()
        assert count > 0, "At least one product should be listed"
        print(f"[TEST] Products displayed: {count} — PASS")

    @pytest.mark.positive
    @pytest.mark.ui
    def test_six_products_listed_by_default(self, logged_in):
        print("\n[TEST] test_six_products_listed_by_default — START")
        inventory = InventoryPage(logged_in)
        count = inventory.get_product_count()
        print(f"[TEST] Product count: {count}")
        assert count == 6
        print("[TEST] test_six_products_listed_by_default — PASS")

    @pytest.mark.positive
    @pytest.mark.ui
    def test_backpack_is_in_product_list(self, logged_in):
        print("\n[TEST] test_backpack_is_in_product_list — START")
        inventory = InventoryPage(logged_in)
        names = inventory.get_all_product_names()
        print(f"[TEST] Looking for '{PRODUCT_NAME}' in: {names}")
        assert PRODUCT_NAME in names, f"'{PRODUCT_NAME}' not found in product list"
        print("[TEST] test_backpack_is_in_product_list — PASS")


class TestAddToCart:
    """Tests for adding products to the cart from the inventory page."""

    @pytest.mark.positive
    @pytest.mark.ui
    def test_cart_badge_increments_on_add(self, logged_in):
        print("\n[TEST] test_cart_badge_increments_on_add — START")
        inventory = InventoryPage(logged_in)
        initial = inventory.get_cart_item_count()
        print(f"[TEST] Initial cart count: {initial}")
        assert initial == 0, "Cart should start empty"

        inventory.add_product_to_cart(PRODUCT_NAME)
        updated = inventory.get_cart_item_count()
        print(f"[TEST] Cart count after adding: {updated}")
        assert updated == 1
        print("[TEST] test_cart_badge_increments_on_add — PASS")

    @pytest.mark.positive
    @pytest.mark.ui
    def test_multiple_items_update_badge_count(self, logged_in):
        print("\n[TEST] test_multiple_items_update_badge_count — START")
        inventory = InventoryPage(logged_in)
        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.add_product_to_cart("Sauce Labs Bike Light")
        count = inventory.get_cart_item_count()
        print(f"[TEST] Cart count after adding 2 items: {count}")
        assert count == 2
        print("[TEST] test_multiple_items_update_badge_count — PASS")


class TestCartPage:
    """Tests for the shopping cart page."""

    @pytest.mark.positive
    @pytest.mark.ui
    def test_added_product_appears_in_cart(self, logged_in):
        print("\n[TEST] test_added_product_appears_in_cart — START")
        inventory = InventoryPage(logged_in)
        inventory.add_product_to_cart(PRODUCT_NAME)
        inventory.go_to_cart()

        cart = CartPage(logged_in)
        items = cart.get_cart_item_names()
        print(f"[TEST] Cart items: {items}")
        assert PRODUCT_NAME in items
        print("[TEST] test_added_product_appears_in_cart — PASS")

    @pytest.mark.positive
    @pytest.mark.ui
    def test_cart_page_title_is_your_cart(self, logged_in):
        print("\n[TEST] test_cart_page_title_is_your_cart — START")
        inventory = InventoryPage(logged_in)
        inventory.add_product_to_cart(PRODUCT_NAME)
        inventory.go_to_cart()

        cart = CartPage(logged_in)
        title = cart.get_page_title()
        print(f"[TEST] Cart page title: '{title}'")
        assert title == "Your Cart"
        print("[TEST] test_cart_page_title_is_your_cart — PASS")


class TestCheckoutFlow:
    """
    End-to-end checkout: add item → cart → filling info → summary → confirm.
    """

    @pytest.mark.positive
    @pytest.mark.ui
    def test_complete_checkout_shows_confirmation(self, logged_in):
        """user completes a full purchase."""
        print("\n[TEST] test_complete_checkout_shows_confirmation — START")

        # Step 1: Add product
        print("[TEST] Step 1 — Adding product to cart")
        inventory = InventoryPage(logged_in)
        inventory.add_product_to_cart(PRODUCT_NAME)

        # Step 2: Go to cart
        print("[TEST] Step 2 — Navigating to cart")
        inventory.go_to_cart()
        cart = CartPage(logged_in)
        count = cart.get_cart_item_count()
        print(f"[TEST] Items in cart: {count}")
        assert count == 1

        # Step 3: Start checkout
        print("[TEST] Step 3 — Starting checkout")
        cart.click_checkout()

        # Step 4: Fill customer info
        print("[TEST] Step 4 — Filling customer information")
        checkout = CheckoutPage(logged_in)
        checkout.fill_customer_info("John", "Doe", "560001")
        checkout.click_continue()

        # Step 5: Verify summary and finish
        print(f"[TEST] Step 5 — On URL: {logged_in.current_url}")
        assert "/checkout-step-two.html" in logged_in.current_url
        total = checkout.get_total_price_text()
        print(f"[TEST] Order total shown: '{total}'")
        checkout.click_finish()

        # Step 6: Confirm success
        print(f"[TEST] Step 6 — On URL: {logged_in.current_url}")
        assert "/checkout-complete.html" in logged_in.current_url
        header = checkout.get_confirmation_header()
        assert "thank you" in header.lower(), (
            f"Expected 'Thank you' in confirmation header, got: '{header}'"
        )
        print("[TEST] test_complete_checkout_shows_confirmation — PASS")

    @pytest.mark.negative
    @pytest.mark.ui
    def test_checkout_without_filling_info_shows_error(self, logged_in):
        """Clicking Continue with blank fields should show a validation error."""
        print("\n[TEST] test_checkout_without_filling_info_shows_error — START")

        inventory = InventoryPage(logged_in)
        inventory.add_product_to_cart(PRODUCT_NAME)
        inventory.go_to_cart()

        print("[TEST] Clicking checkout without filling any info")
        CartPage(logged_in).click_checkout()

        checkout = CheckoutPage(logged_in)
        checkout.click_continue()

        assert checkout.is_error_displayed(), "Validation error should appear"
        error_text = checkout.get_error_message()
        print(f"[TEST] Validation error text: '{error_text}'")
        assert error_text.strip() != "", "Error message should not be empty"
        assert "/checkout-step-two.html" not in logged_in.current_url, (
            "Should not advance to step two without valid info"
        )
        print("[TEST] test_checkout_without_filling_info_shows_error — PASS")
