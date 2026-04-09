import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser_setup(request) :
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "firefox":
        driver = webdriver.Firefox()

    elif browser == "edge":
        driver = webdriver.Edge()

    elif browser == "headless":
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        driver = webdriver.Chrome(options = chrome_options)

    else :
        print("invalid browser")
        driver = None


    driver.maximize_window()
    request.cls.driver = driver
    yield driver
    driver.quit()






