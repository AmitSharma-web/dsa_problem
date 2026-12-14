# Move Zeroes

- **Day:** `Day 01`
- **Level:** `Level 01`
- **Question:** `Question 02`
- **Difficulty:** `Easy`
- **Topic:** `Arrays & Hashing`
- **Status:** `Solved & Verified by AutoDailySolver Sandbox`

---

## 📝 Problem Statement

**Problem Statement**
Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

**Note** that you must do this **in-place** without making a copy of the array.

**Constraints**
- `1 <= nums.length <= 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`

**Examples**

Example 1:
Input: `nums = [0,1,0,3,12]`
Output: `[1,3,12,0,0]`

Example 2:
Input: `nums = [0]`
Output: `[0]`

Example 3:
Input: `nums = [1,2,3,0,0]`
Output: `[1,2,3,0,0]`

---

## 💻 Starter Function

```python
from typing import List

def moveZeroes(nums: List[int]) -> None:
    """
    Modify nums in-place to move all zeros to the end while preserving the order of non-zero elements.
    """
    pass
```

---

## 🧠 AI Auto-Think Pedagogical Reasoning

> The previous question practiced a basic linear search to find the first occurrence of a target, reinforcing simple sequential traversal. To build on that, the next logical step is to introduce a complementary twist: an in-place constraint that requires modifying the array during a single pass. 'Move Zeroes' fits perfectly—it still uses linear traversal but adds a dual-pointer (slow/fast) technique to relocate non-zero elements forward and fill the remainder with zeros, emphasizing edge‑boundary handling and in-place updates without extra space. This avoids duplicating the search‑only mechanics while reinforcing core array manipulation patterns.
---

## 📁 Files

- [`solution.py`](solution.py) — Optimal solution implementation.
- [`test_solution.py`](test_solution.py) — Comprehensive unit test suite.

*Automated, verified, and committed by [AutoDailySolver](https://github.com/sumitkumar1233edeedad/auto-daily-solver).*
