
import pytest

from selenium import webdriver



def pytest_addoption(parser):
    parser.addoption("--browser",action="store",default="chrome",help="chrome or firefox or edge")

@pytest.fixture()

def driver(request):
    browser=request.config.getoption("--browser")

    if browser.lower() == "chrome":
        driver=webdriver.Chrome()

    elif browser.lower() == "edge":
        driver = webdriver.Edge()
    elif browser.lower() == "firefox":
        driver = webdriver.Firefox()

    else:
        return ValueError("This website is not accepted")

    driver.maximize_window()
    yield driver
    driver.quit()


# def driver():
#     driver=webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()