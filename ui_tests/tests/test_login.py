"""
UI Tests — Login page (www.saucedemo.com)

Positive:  valid user can log in and reach the inventory page.
Negative:  locked-out user sees a meaningful error message.
"""
import pytest
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.inventory_page import InventoryPage


class TestLogin:

    @pytest.mark.positive
    @pytest.mark.ui
    def test_valid_login_redirects_to_inventory(self, driver):
        """Standard user with correct credentials should land on /inventory.html."""
        print("\n[TEST] test_valid_login_redirects_to_inventory — START")
        login_page = LoginPage(driver)
        login_page.login()

        current_url = driver.current_url
        print(f"[TEST] Current URL after login: {current_url}")
        assert "/inventory.html" in current_url, (
            f"Expected /inventory.html in URL, got: {current_url}"
        )
        print("[TEST] test_valid_login_redirects_to_inventory — PASS")

    @pytest.mark.positive
    @pytest.mark.ui
    def test_inventory_page_title_after_login(self, driver):
        """After login the page title should be 'Products'."""
        print("\n[TEST] test_inventory_page_title_after_login — START")
        LoginPage(driver).login()
        inventory_page = InventoryPage(driver)
        title = inventory_page.get_page_title()
        print(f"[TEST] Inventory page title: '{title}'")
        assert title == "Products"
        print("[TEST] test_inventory_page_title_after_login — PASS")

    @pytest.mark.negative
    @pytest.mark.ui
    def test_locked_out_user_sees_error(self, driver):
        """Locked-out user should see a specific error message, not enter the app."""
        print("\n[TEST] test_locked_out_user_sees_error — START")
        login_page = LoginPage(driver)
        login_page.login(username=LoginPage.LOCKED_USERNAME, password=LoginPage.VALID_PASSWORD)

        assert login_page.is_error_displayed(), "Error message should be visible"
        error_text = login_page.get_error_message()
        print(f"[TEST] Error text received: '{error_text}'")
        assert "locked out" in error_text.lower(), (
            f"Expected 'locked out' in error message, got: '{error_text}'"
        )
        print("[TEST] test_locked_out_user_sees_error — PASS")

    @pytest.mark.negative
    @pytest.mark.ui
    def test_wrong_password_shows_error(self, driver):
        """Incorrect password should show an error and stay on the login page."""
        print("\n[TEST] test_wrong_password_shows_error — START")
        login_page = LoginPage(driver)
        login_page.login(username=LoginPage.VALID_USERNAME, password="wrong_password")

        assert login_page.is_error_displayed(), "Error message should be visible"
        current_url = driver.current_url
        print(f"[TEST] URL after wrong password: {current_url}")
        assert "/inventory.html" not in current_url, (
            "User should NOT be redirected to inventory with wrong password"
        )
        print("[TEST] test_wrong_password_shows_error — PASS")
