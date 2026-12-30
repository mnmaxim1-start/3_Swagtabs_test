from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, selenium):
        self.selenium = selenium
        self.wait = WebDriverWait(selenium, 5)

    def wait_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
