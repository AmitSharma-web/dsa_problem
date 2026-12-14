from typing import List

def linear_search(nums: List[int], target: int) -> int:
    """ Return the index of the first occurrence of target in nums. If target is not found, return -1. """
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1