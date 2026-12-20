import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):
    def setUp(self):
        # Инициализация браузера
        chrome_options = Options()

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(5)

        self.calc_page = CalculatorPage(self.driver)
        self.calc_page.open()

    def tearDown(self):
        # Закрытие сессии после каждого теста
        if self.driver:
            self.driver.quit()

    def test_increment_decrement(self):
        # Нажать + три раза, a = 3
        for _ in range(3):
            self.calc_page.increment_first_number()

    def test_addition(self):
        self.calc_page.enter_first_number("5")
        self.calc_page.enter_second_number("3")
        self.calc_page.select_operation("+")
        result = self.calc_page.get_result()
        self.assertIn("8", result, f"Ожидался результат 8, получено: {result}")

    def test_subtraction(self):
        self.calc_page.enter_first_number("10")
        self.calc_page.enter_second_number("4")
        self.calc_page.select_operation("-")
        result = self.calc_page.get_result()
        self.assertIn("6", result, f"Ожидался результат 6, получено: {result}")

    def test_multiplication(self):
        self.calc_page.enter_first_number("6")
        self.calc_page.enter_second_number("7")
        self.calc_page.select_operation("*")
        result = self.calc_page.get_result()
        self.assertIn("42", result, f"Ожидался результат 42, получено: {result}")

    def test_division(self):
        self.calc_page.enter_first_number("8")
        self.calc_page.enter_second_number("2")
        self.calc_page.select_operation("/")
        result = self.calc_page.get_result()
        self.assertIn("4", result, f"Ожидался результат 4, получено: {result}")

    # деление на 0
    def test_division_by_zero(self):
        self.calc_page.enter_first_number("5")
        self.calc_page.enter_second_number("0")
        self.calc_page.select_operation("/")
        result = self.calc_page.get_result()
        self.assertTrue(
            "NaN" in result or "Infinity" in result,
            f"Ожидалась корректная обработка деления на ноль (NaN/Infinity), получено: {result}"
        )

    def test_edge_case_large_numbers(self):
        self.calc_page.enter_first_number("999999")
        self.calc_page.enter_second_number("999999")
        self.calc_page.select_operation("*")
        result = self.calc_page.get_result()
        self.assertIn("999998000001", result, f"Ожидался результат 999998000001, получено: {result}")

