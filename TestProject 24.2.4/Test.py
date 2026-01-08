import pytest

from app.calculator import Calculator

class TestCalc:

    def test_adding(self):
        self.calculator = Calculator
        assert self.calculator.adding(self,5,7) == 12

    def test_subtraction(self):
        self.calculator = Calculator
        assert self.calculator.subtraction(self,7,4) == 3

    def test_multiplication(self):
        self.calculator = Calculator
        assert self.calculator.multiply(self,5,7) == 35

    def test_division(self):
        self.calculator = Calculator
        assert self.calculator.division(self,12,2) == 6

    def teardown(self):
        print('Выполнение метода Teardown')