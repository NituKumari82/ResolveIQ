import unittest
from collection import total
class CollectionTests(unittest.TestCase):
    def test_paid_and_settled(self):
        self.assertEqual(total([{'amount':800,'status':'paid'},{'amount':200,'status':'settled'},{'amount':500,'status':'failed'}]),1000)
    def test_failed_excluded(self):
        self.assertEqual(total([{'amount':100,'status':'failed'}]),0)
    def test_refund_excluded(self):
        self.assertEqual(total([{'amount':100,'status':'refunded'}]),0)
    def test_empty(self):
        self.assertEqual(total([]),0)
if __name__ == '__main__': unittest.main()
