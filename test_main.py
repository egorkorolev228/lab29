import unittest
from main import classify

class TestClassify(unittest.TestCase):
    def test_payment(self):
        self.assertEqual(classify('Оплата билета'), 'payment')

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            classify('')

if __name__ == '__main__':
    unittest.main()