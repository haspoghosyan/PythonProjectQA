import os
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from config import settings
from pages.login_page import LoginPage
from pages.my_info_page import MyInfoPage

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome headless")


@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless") or os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver_path = os.getenv("CHROMEDRIVER_PATH")
    service = Service(driver_path) if driver_path else Service()
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(0)  # explicit waits only
    request.node.driver = drv
    yield drv
    drv.quit()


@pytest.fixture
def my_info(driver):
    LoginPage(driver).login()
    return MyInfoPage(driver).open_personal_details()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    drv = getattr(item, "driver", None)
    if report.when == "call" and report.failed and drv is not None:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{stamp}.png")
        drv.save_screenshot(path)
        report.extras = getattr(report, "extras", [])
        try:
            import pytest_html

            report.extras.append(pytest_html.extras.png(drv.get_screenshot_as_base64()))
        except Exception:
            pass
