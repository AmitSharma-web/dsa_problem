import unittest
from typing import List

def linear_search(nums: List[int], target: int) -> int:
    """ Return the index of the first occurrence of target in nums. If target is not found, return -1. """
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1

class TestLinearSearch(unittest.TestCase):
    def test_first_occurrence(self):
        nums = [4,5,6,7,0,1,2]
        target = 0
        self.assertEqual(linear_search(nums, target), 4)

    def test_target_not_found(self):
        nums = [1,2,3,4,5]
        target = 6
        self.assertEqual(linear_search(nums, target), -1)

    def test_empty_array(self):
        nums = []
        target = 5
        self.assertEqual(linear_search(nums, target), -1)

    def test_multiple_occurrences(self):
        nums = [1,2,2,2,3]
        target = 2
        self.assertEqual(linear_search(nums, target), 1)

    def test_negative_numbers(self):
        nums = [-10, -3, 0, -3, 5]
        target = -3
        self.assertEqual(linear_search(nums, target), 1)

if __name__ == '__main__':
    unittest.main()