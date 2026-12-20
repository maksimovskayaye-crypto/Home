from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

        # Приватные локаторы
        self._first_number_input = (By.CSS_SELECTOR, "input[ng-model='a']")
        self._second_number_input = (By.CSS_SELECTOR, "input[ng-model='b']")
        self._operation_dropdown = (By.CSS_SELECTOR, "select[ng-model='operation']")
        self._result_text = (By.CSS_SELECTOR, "b.result")

    def open(self):
        self.driver.get(self.url)

    def enter_first_number(self, num: str):
        el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._first_number_input)
        )
        el.clear()
        el.send_keys(str(num))

    def enter_second_number(self, num: str):
        el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._second_number_input)
        )
        el.clear()
        el.send_keys(str(num))

    def increment_first_number(self):
        btn = self.driver.find_element(By.CSS_SELECTOR, "button.increment-a")
        btn.click()

    def decrement_first_number(self):
        btn = self.driver.find_element(By.CSS_SELECTOR, "button.decrement-a")
        btn.click()

    def select_operation(self, operation: str):
        el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self._operation_dropdown)
        )
        select = Select(el)
        select.select_by_value(operation)

    def get_result(self) -> str:
        el = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self._result_text)
        )
        return el.text