# Linear Search: First Occurrence of Target

- **Day:** `Day 01`
- **Level:** `Level 01`
- **Question:** `Question 01`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Description**
Given an integer array `nums` and an integer `target`, return the index of the first occurrence of `target` in `nums`. If `target` does not exist in the array, return `-1`.

**Constraints**
- `0 <= len(nums) <= 10^5`
- `-10^9 <= nums[i], target <= 10^9`

**Examples**
Example 1:
```
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
Explanation: The target 0 appears at index 4.
```
Example 2:
```
Input: nums = [1,2,3,4,5], target = 6
Output: -1
Explanation: 6 is not present in the array.
```
Example 3:
```
Input: nums = [], target = 5
Output: -1
Explanation: Empty array yields -1.
```

---

## 💻 Starter Function

```python
from typing import List\n\ndef linear_search(nums: List[int], target: int) -> int:\n    ''' Return the index of the first occurrence of target in nums. If target is not found, return -1. '''\n    for i, num in enumerate(nums):\n        if num == target:\n            return i\n    return -1
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> This is the inaugural problem of the sprint, designed to establish the core mechanic of linear traversal and direct indexing. By asking for the first occurrence of a target via a simple scan, learners practice the fundamental pattern of iterating through an array, comparing each element, and returning upon match—a building block for more complex hashing and array manipulation tasks. Since no problems have been solved yet, there is no risk of duplication; the focus remains purely on linear search without auxiliary data structures, ensuring a clean introduction to the Arrays & Hashing theme.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
