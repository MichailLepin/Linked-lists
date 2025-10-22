import unittest
from kdz import add_to_back_2, remove_from_end

class TestRemoveFromEnd(unittest.TestCase):
    def test_remove_from_end_single_element(self):
        head = tail = None
        head, tail = add_to_back_2(10, head, tail)
        result = remove_from_end(head)
        self.assertIsNone(result)

if __name__ == '__main__':
    unittest.main()
