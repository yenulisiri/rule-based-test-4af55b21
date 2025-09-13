import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        self.assertEqual(self.calculator.add(2.5, 3.7), 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_mixed_sign_floats(self):
        self.assertEqual(self.calculator.add(5.0, -2.5), 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_positive_floats(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_from_positive(self):
        self.assertEqual(self.calculator.subtract(7.0, -3.5), 10.5)
        self.assertEqual(self.calculator.getResult(), 10.5)

    def test_multiply_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        self.assertEqual(self.calculator.multiply(3.2, -2.0), -6.4)
        self.assertEqual(self.calculator.getResult(), -6.4)

    def test_divide_positive_floats(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_and_positive(self):
        self.assertEqual(self.calculator.divide(-15.0, 3.0), -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(5.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 5)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_clear(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result(self):
        calculator = Calculator(5.0)
        self.assertEqual(calculator.getResult(), 5.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('builtins.print')
    def test_addition_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.0 + 5.0 = 15.0")

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('builtins.print')
    def test_subtraction_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.0 - 5.0 = 5.0")

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('builtins.print')
    def test_multiplication_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.0 * 5.0 = 50.0")

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('builtins.print')
    def test_division_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("10.0 / 2.0 = 5.0")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_division_by_zero_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Calculator cleared. Result is 0.0")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_choice_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice. Please try again.")

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('builtins.print')
    def test_invalid_number_input_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid input. Please enter a valid number.")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_user_interaction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Goodbye!")

    @patch('builtins.input', side_effect=['1', '1.000000000000001', '2.000000000000002', '6'])
    @patch('builtins.print')
    def test_addition_precision(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("1.000000000000001 + 2.000000000000002 = 3.000000000000003")