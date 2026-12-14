import unittest
from typing import List

class TestMoveZeroes(unittest.TestCase):
    def test_example1(self):
        nums = [0,1,0,3,12]
        moveZeroes(nums)
        self.assertEqual(nums, [1,3,12,0,0])

    def test_example2(self):
        nums = [0]
        moveZeroes(nums)
        self.assertEqual(nums, [0])

    def test_example3(self):
        nums = [1,2,3,0,0]
        moveZeroes(nums)
        self.assertEqual(nums, [1,2,3,0,0])

    def test_all_zeros(self):
        nums = [0,0,0,0]
        moveZeroes(nums)
        self.assertEqual(nums, [0,0,0,0])

    def test_no_zeros(self):
        nums = [5,4,3,2,1]
        moveZeroes(nums)
        self.assertEqual(nums, [5,4,3,2,1])

    def test_mixed_negative(self):
        nums = [-1,0,-2,0,3]
        moveZeroes(nums)
        self.assertEqual(nums, [-1,-2,3,0,0])

    def test_single_nonzero(self):
        nums = [7]
        moveZeroes(nums)
        self.assertEqual(nums, [7])

if __name__ == "__main__":
    unittest.main()