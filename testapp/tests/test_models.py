from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_calculator_creation(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.result, 0.0)

    def test_add_method(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.add(5.0, 3.0), 8.0)

    def test_subtract_method(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.subtract(5.0, 3.0), 2.0)

    def test_multiply_method(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.multiply(5.0, 3.0), 15.0)

    def test_divide_method(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.divide(6.0, 3.0), 2.0)

    def test_divide_by_zero(self):
        calculator = Calculator.objects.create()
        with self.assertRaises(ValueError) as context:
            calculator.divide(6.0, 0.0)
        self.assertTrue("Cannot divide by zero." in str(context.exception))

    def test_get_result_method(self):
        calculator = Calculator.objects.create(result=10.0)
        self.assertEqual(calculator.get_result(), 10.0)

    def test_clear_method(self):
        calculator = Calculator.objects.create(result=10.0)
        calculator.clear()
        self.assertEqual(calculator.result, 0.0)