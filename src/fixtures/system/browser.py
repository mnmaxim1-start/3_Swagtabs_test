import pytest
from selenium.webdriver import Chrome
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options as ChromeOptions

@pytest.fixture(scope='class')
def selenium():
    options = ChromeOptions()
    driver = Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()
