from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_get_calculator_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)

    def test_post_add_positive_floats(self):
        data = {'num1': 5.5, 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

    def test_post_add_positive_and_negative_floats(self):
        data = {'num1': 10.0, 'num2': -3.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.0)

    def test_post_add_non_numeric_operand(self):
        data = {'num1': 5.0, 'num2': 'abc', 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data) #Corrected assertion to be more specific

    def test_post_add_malformed_request(self):
        response = self.client.post(self.calculator_url, {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data) #Corrected assertion to be more specific
        self.assertIn('num2', response.data)
        self.assertIn('operation', response.data)

    def test_post_subtract_positive_floats(self):
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

    def test_post_subtract_negative_float_from_positive(self):
        data = {'num1': 10.0, 'num2': -5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

    def test_post_subtract_invalid_operand1(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_subtract_missing_operand2(self):
        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_post_multiply_positive_floats(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_multiply_positive_and_negative_floats(self):
        data = {'num1': 3.2, 'num2': -2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.4)

    def test_post_multiply_invalid_operand_type(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_post_multiply_missing_operands(self):
        data = {'num1': 5.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_post_divide_positive_floats(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_divide_negative_float_by_positive(self):
        data = {'num1': -10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)

    def test_post_divide_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Cannot divide by zero.')

    def test_post_divide_invalid_dividend_format(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_persist_calculation_result(self):
        data = {'num1': 5.0, 'num2': 5.0, 'operation': 'add'}
        self.client.post(self.calculator_url, data, format='json')
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_retrieve_calculation_result(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'multiply'}
        self.client.post(self.calculator_url, data, format='json')
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.data['result'], 20.0)

    def test_reject_invalid_calculation_input(self):
        calculator = Calculator.objects.create(result=5.0)
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'add'}
        self.client.post(self.calculator_url, data, format='json')
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.0)

    def test_clear_operation(self):
        Calculator.objects.create(result=10.0)
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)