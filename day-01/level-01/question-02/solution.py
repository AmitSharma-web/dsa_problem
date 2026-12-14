from typing import List

def moveZeroes(nums: List[int]) -> None:
    '''
    Modify nums in-place to move all zeros to the end while preserving the order of non-zero elements.
    Uses a two-pointer approach: `last_non_zero_found_at` tracks the position to place the next non-zero.
    '''
    last_non_zero_found_at = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[last_non_zero_found_at], nums[i] = nums[i], nums[last_non_zero_found_at]
            last_non_zero_found_at += 1