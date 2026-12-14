import unittest
from unittest.mock import MagicMock

class BankAccount:
    def __init__(self, acc_id, bal=0):
        if bal < 0:
            raise ValueError()
        self.acc_id = acc_id
        self.bal = bal
    def depos(self, summ):
        if summ <= 0:
            raise ValueError()
        self.bal += summ
    def pay(self, summ):
        if summ <= 0:
            raise ValueError()
        if summ > self.bal:
            raise ValueError("не хватает денег")
        self.bal -= summ
    def get_bal(self):
        return self.bal

# тесты
class TestBank(unittest.TestCase):
    def test_create(self):
        a = BankAccount("123", 100)
        self.assertEqual(a.get_bal(), 100)
        b = BankAccount("321")
        self.assertEqual(b.get_bal(), 0)
    def test_create_error(self):
        with self.assertRaises(ValueError):
            BankAccount("123", -100)
    def test_depos(self):
        a = BankAccount("123", 100)
        a.depos(50)
        self.assertEqual(a.get_bal(), 150)
    def test_depos_error(self):
        a = BankAccount("123", 100)
        with self.assertRaises(ValueError):
            a.depos(0)
        with self.assertRaises(ValueError):
            a.depos(-50)
        self.assertEqual(a.get_bal(), 100)
    def test_payment(self):
        a = BankAccount("123", 100)
        a.pay(50)
        self.assertEqual(a.get_bal(), 50)
        a.pay(50)
        self.assertEqual(a.get_bal(), 0)
    def test_payment_error(self):
        a = BankAccount("123", 100)
        with self.assertRaisesRegex(ValueError, "не хватает денег"):
            a.pay(200)
        self.assertEqual(a.get_bal(), 100)
    def test_payment_summ(self):
        a = BankAccount("123", 100)
        with self.assertRaises(ValueError):
            a.pay(0)
        with self.assertRaises(ValueError):
            a.pay(-50)
        self.assertEqual(a.get_bal(), 100)
    def test_bal(self):
        a = BankAccount("123")
        a.depos(500)
        a.pay(200)
        self.assertEqual(a.get_bal(), 300)
    def test_mock(self):
        a = BankAccount("123", 100)
        a.depos = MagicMock(wraps=a.depos)
        a.depos(50)
        a.depos.assert_called_once_with(50)
        self.assertEqual(a.get_bal(), 150)

if __name__ == "__main__":
    unittest.main()
