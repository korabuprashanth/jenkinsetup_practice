from selenium import webdriver
import pytest
from selenium.webdriver.support import expected_conditions as EC
from Utilities.configreader import get_config
from Pages.Basepage import BasePage
from Pages.Loginpage import LoginPage
import time
import allure

@pytest.fixture(scope='session')
def config():
    return get_config()

@pytest.fixture
def driver(config):
    browser=config["browser"].strip().lower()
    print(browser)
    if browser=="chrome":
        driver=webdriver.Chrome()
    else:
         raise ValueError(f"Unsupported browser: {browser}")
    try:
        yield driver
    finally:
        driver.quit()

@pytest.fixture
def loggedin(config,driver):
    url=config["url"]
    driver.get(url)
    loginpage=LoginPage(driver)
    loginpage.enter_username(config["username"])
    loginpage.enter_password(config["password"])
    loginpage.click_loginbtn()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"{item.name}-failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as error:
                print(f"Could not attach Allure screenshot: {error}")







