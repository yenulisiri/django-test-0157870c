from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, OperationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculatorSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.result, 10.0)

    def test_calculator_serializer_update(self):
        calculator = Calculator.objects.create(result=5.0)
        data = {'result': 15.0}
        serializer = CalculatorSerializer(calculator, data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.result, 15.0)

    def test_operation_serializer_valid_data(self):
        data = {'num1': 5.0, 'num2': 3.0, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['num1'], 5.0)
        self.assertEqual(serializer.validated_data['num2'], 3.0)
        self.assertEqual(serializer.validated_data['operation'], 'add')

    def test_operation_serializer_invalid_data(self):
        data = {'num1': 'abc', 'num2': 3.0, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_operation_serializer_missing_data(self):
        data = {'num1': 5.0, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)