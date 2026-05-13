import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "reports", "screenshots")
EDGE_DRIVER_PATH = r"C:\Users\User\Downloads\sdet_project (1)\sdet_project\msedgedriver.exe"


def pytest_configure(config):
    config.addinivalue_line("markers", "positive: mark test as positive case")
    config.addinivalue_line("markers", "negative: mark test as negative case")
    config.addinivalue_line("markers", "api: mark test as API test")
    config.addinivalue_line("markers", "ui: mark test as UI test")


@pytest.fixture(scope="function")
def driver():
    print("\n[DRIVER] Launching Edge browser")
    options = Options()
    options.add_argument("--start-maximized")
    service = Service(executable_path=EDGE_DRIVER_PATH)
    browser = webdriver.Edge(service=service, options=options)
    browser.implicitly_wait(10)
    print("[DRIVER] Edge browser launched successfully")
    yield browser
    print("[DRIVER] Closing Edge browser")
    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver") or item.funcargs.get("logged_in")
        if driver:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace(" ", "_")
            filepath = os.path.join(SCREENSHOT_DIR, f"FAILED_{test_name}_{timestamp}.png")
            driver.save_screenshot(filepath)
            print(f"\n[SCREENSHOT] Test failed — screenshot saved: {filepath}")