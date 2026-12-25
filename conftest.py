# conftest.py

import pytest
import sys
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://automationexercise.com"
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

@pytest.fixture(scope="function")
def driver():
    options = Options()
    if os.getenv("CI"):
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(8)            # like defaultCommandTimeout in Cypress
    driver.maximize_window()
    yield driver
    driver.quit()                        # runs after each test, like cy.clearCookies()

@pytest.fixture(scope="function")
def base_url():
    return BASE_URL

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if report.when == "call" and report.failed and driver:
        print("Failed at URL:", driver.current_url)
        driver.save_screenshot(f"{item.name}.png")