# 34. Find First and Last Position of Element in Sorted Array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)
![Topic](https://img.shields.io/badge/Topic-Binary%20Search-orange)
![Pattern](https://img.shields.io/badge/Pattern-First%20%26%20Last%20Occurrence-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)

🔗 [LeetCode Problem](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

---

## 📖 Problem in Simple Words

You are given an array `nums` sorted in **non-decreasing order** (duplicates allowed) and a number `target`.

Return the **first index** and the **last index** where `target` appears, as `[first, last]`.

If `target` is not in the array, return `[-1, -1]`.

Required time complexity: **O(log n)**.

### Examples

| Input | Output | Why |
|---|---|---|
| `nums = [5,7,7,8,8,10]`, `target = 8` | `[3, 4]` | 8 appears at indices 3 and 4 |
| `nums = [5,7,7,8,8,10]`, `target = 6` | `[-1, -1]` | 6 is not in the array |
| `nums = []`, `target = 0` | `[-1, -1]` | Empty array |
| `nums = [2,2,2,2]`, `target = 2` | `[0, 3]` | The whole array is the target |

### Constraints (the important ones)

- 0 ≤ `len(nums)` ≤ 10⁵
- `nums` is sorted in non-decreasing order, so **duplicates are possible**
- Must run in O(log n)

> 💡 Clues: **"sorted"** + **"O(log n)"** → binary search. **"first and last"** → the array has duplicates, so plain binary search (problem 704) isn't enough: it returns *any* matching index.

---

## 🧠 Intuition (Easy Language)

Plain binary search finds *a* copy of `target`, but not necessarily the **first** or **last** one:

```
nums = [5, 7, 7, 8, 8, 8, 8, 10]      target = 8
                     ^ binary search may land here (index 4) and stop
first = 3, last = 6
```

### The tempting but wrong idea: expand outward

After finding one `8`, walk left and right until the value changes.
That works, but if the array is `[8, 8, 8, ..., 8]` you walk across the **entire array** → **O(n)**. It breaks the O(log n) requirement.

### The right idea: don't stop when you find it

When we find `target` at `mid`, we **record it as a possible answer** and **keep searching**:

- To find the **first** occurrence: found it? Save `mid`, then look **further left** (`high = mid - 1`) in case an earlier copy exists.
- To find the **last** occurrence: found it? Save `mid`, then look **further right** (`low = mid + 1`) in case a later copy exists.

So the problem becomes **two binary searches**: one that leans left, one that leans right. Each is O(log n).

---

## 🛠️ Approach: Two Binary Searches That Keep Going

Both searches use the classic template (`low <= high`) from problem 704, with one change: **a match doesn't end the search**.

```
findFirst:                              findLast:
  if nums[mid] == target:                 if nums[mid] == target:
      ans = mid                               ans = mid
      high = mid - 1   # go LEFT              low = mid + 1    # go RIGHT
  elif nums[mid] < target:                elif nums[mid] < target:
      low = mid + 1                           low = mid + 1
  else:                                   else:
      high = mid - 1                          high = mid - 1
```

`ans` starts as `-1`, so if `target` never appears, it stays `-1`.

### Why is it correct?

**Invariant:** `ans` always holds the best (leftmost for first, rightmost for last) match seen so far, and the part of the array we haven't discarded may still contain a better one. When the loop ends, nothing better exists.

### Why does the loop still end?

Every iteration changes `low` or `high` by `mid ± 1`, so the range shrinks every time. 

---

## 🔍 Dry Run

`nums = [5, 7, 7, 8, 8, 10]`, `target = 8`

### `findFirst()`

| Step | low | high | mid | nums[mid] | Decision | ans |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 < 8 → `low = 3` | -1 |
| 2 | 3 | 5 | 4 | 8 | match → save, `high = 3` | 4 |
| 3 | 3 | 3 | 3 | 8 | match → save, `high = 2` | 3 |
| 4 | 3 | 2 | – | – | `low > high` → stop | **3** |

### `findLast()`

| Step | low | high | mid | nums[mid] | Decision | ans |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 7 | 7 < 8 → `low = 3` | -1 |
| 2 | 3 | 5 | 4 | 8 | match → save, `low = 5` | 4 |
| 3 | 5 | 5 | 5 | 10 | 10 > 8 → `high = 4` | 4 |
| 4 | 5 | 4 | – | – | `low > high` → stop | **4** |

Result: `[3, 4]` ✅

**Target not present** (`target = 6`): `findFirst` never matches, so `ans` stays `-1` → `[-1, -1]` ✅

---

## 💻 Solutions (Python)

### 1. Two binary searches with answer tracking ✅

```python
class Solution(object):
    def searchRange(self, nums, target):
        def findFirst():
            low = 0
            high = len(nums) - 1
            ans = -1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] == target:
                    ans = mid
                    high = mid - 1
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            return ans

        def findLast():
            low = 0
            high = len(nums) - 1
            ans = -1
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] == target:
                    ans = mid
                    low = mid + 1
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            return ans

        return [findFirst(), findLast()]
```

### 2. One helper with a flag (less repetition)

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def search(find_first: bool) -> int:
            low, high, ans = 0, len(nums) - 1, -1
            while low <= high:
                mid = low + (high - low) // 2
                if nums[mid] == target:
                    ans = mid
                    if find_first:
                        high = mid - 1
                    else:
                        low = mid + 1
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            return ans

        first = search(True)
        if first == -1:
            return [-1, -1]
        return [first, search(False)]
```

The early return skips the second search when the target doesn't exist.

### 3. Lower bound + upper bound

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lower_bound() -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = lo + (hi - lo) // 2
                if nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo

        def upper_bound() -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = lo + (hi - lo) // 2
                if nums[mid] <= target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo

        first = lower_bound()
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, upper_bound() - 1]
```

### 4. Python built-in

```python
from bisect import bisect_left, bisect_right

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        first = bisect_left(nums, target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        return [first, bisect_right(nums, target) - 1]
```

---

## ⏱️ Complexity

| Approach | Time | Space |
|---|---|---|
| Find one match, expand outward | O(n) worst case | O(1) |
| **Two binary searches** | **O(log n)** | **O(1)** |
| Lower + upper bound | O(log n) | O(1) |

**Why O(log n)?** Two binary searches, each O(log n): `2 × log n` is still O(log n).

---

## 🧩 Pattern: First / Last Occurrence (Boundary Search)

> "Found it? Save it and **keep searching** in one direction for a better one."

| | 704 | 34 (this problem) |
|---|---|---|
| Match found | `return mid` immediately | Save `ans = mid`, **keep going** |
| To find first | – | `high = mid - 1` |
| To find last | – | `low = mid + 1` |
| Duplicates | Returns any index | Handles them correctly |

### Two ways to write the same idea

| Style | First occurrence | Last occurrence |
|---|---|---|
| **Answer tracking** (your solution) | Match → save, `high = mid - 1` | Match → save, `low = mid + 1` |
| **Bounds** (35 and 744 style) | `lower_bound(target)` | `upper_bound(target) - 1` |

Both are O(log n). Answer tracking uses the familiar `low <= high` template and is easy to follow. The bounds style shares code with problems 35 and 744 and needs one existence check at the end.

**Pattern recognition checklist:**

- ✅ Sorted array with **duplicates**
- ✅ "First / last / leftmost / rightmost position"
- ✅ "How many times does X appear?" → `last - first + 1`
- ✅ Need O(log n), so you can't expand outward

**Related problems:**

| Problem | Connection |
|---|---|
| 35. Search Insert Position | Lower bound |
| 744. Smallest Letter Greater Than Target | Upper bound |
| 704. Binary Search | The base template |
| 278. First Bad Version | "First True" in `F…F T…T` |
| 1351. Count Negative Numbers | Boundary search in each row |

---

## 🧪 Edge Cases

| Case | Example | Expected |
|---|---|---|
| Target appears once | `[1,2,3], 2` | `[1, 1]` |
| Target appears many times | `[5,7,7,8,8,10], 8` | `[3, 4]` |
| Whole array is the target | `[2,2,2,2], 2` | `[0, 3]` |
| Target at the start | `[1,1,2,3], 1` | `[0, 1]` |
| Target at the end | `[1,2,3,3], 3` | `[2, 3]` |
| Target missing (in a gap) | `[5,7,7,8,8,10], 6` | `[-1, -1]` |
| Target smaller / larger than all | `[1,2,3], 0` / `[1,2,3], 9` | `[-1, -1]` |
| Empty array | `[], 0` | `[-1, -1]` |
| Single element, match | `[1], 1` | `[0, 0]` |
| Single element, no match | `[1], 2` | `[-1, -1]` |

---

## 🎤 Interview Questions & Answers

**Q1. Why can't you use plain binary search?**
It returns *any* index of the target. With duplicates, you need the first and last.

**Q2. Why not find one match and expand left and right?**
If all elements equal the target, expanding walks through the whole array: O(n). The problem needs O(log n).

**Q3. How does `findFirst` work?**
On a match it saves the index and searches the **left** half (`high = mid - 1`) for an earlier copy. The last saved index is the leftmost match.

**Q4. How does `findLast` work?**
Mirror image: on a match it saves the index and searches the **right** half (`low = mid + 1`).

**Q5. What is the time complexity?**
O(log n): two binary searches. Space is O(1).

**Q6. Why initialize `ans = -1`?**
If the target never matches, `ans` stays `-1`, which is exactly the "not found" answer.

**Q7. How does this relate to lower and upper bound?**
`first = lower_bound(target)` and `last = upper_bound(target) - 1`, after checking that the target exists at `first`. It's the same idea written differently.

**Q8. How do you count how many times a number appears?**
`last - first + 1` if found, else `0`. Equivalent to `upper_bound - lower_bound`.

**Q9. Can you make it faster by skipping the second search?**
Yes: if `findFirst()` returns `-1`, return `[-1, -1]` immediately.

**Q10. Can you search once instead of twice?**
Find any match with one search, then you still need two more boundary searches (left part and right part). Two searches over the full array is simpler and just as fast.

**Q11. Why `(low + high) // 2` is OK in Python but `low + (high - low) // 2` is preferred elsewhere?**
Python integers don't overflow. In C++/Java, `low + high` can exceed the int limit for huge arrays.

**Q12. What if the array were sorted in descending order?**
Flip the comparisons (`nums[mid] > target` moves right).

---

## ⚠️ Common Mistakes

1. Returning `mid` immediately on a match (that's 704, not 34)
2. Using `low = mid + 1` in `findFirst` (or `high = mid - 1` in `findLast`): the directions get swapped
3. Forgetting to save `ans` before moving the pointer, so the match is lost
4. Expanding outward from one match: O(n) in the worst case
5. Not returning `[-1, -1]` when the target is missing
6. Using the bounds style but skipping the final check `nums[first] == target`

---

## 📝 Key Takeaways

- With duplicates, **a match doesn't end the search**: save it and keep going
- First occurrence → search **left** after a match; last occurrence → search **right**
- Two O(log n) searches = O(log n)
- Equivalent to `lower_bound` and `upper_bound - 1`
- Count of occurrences = `last - first + 1`

---

## 🔗 Related Problems

- [704. Binary Search](./704_Binary_Search.md)
- [35. Search Insert Position](./35_Search_Insert_Position.md)
- [744. Find Smallest Letter Greater Than Target](./744_Find_Smallest_Letter_Greater_Than_Target.md)
- [1351. Count Negative Numbers in a Sorted Matrix](./1351_Count_Negative_Numbers_in_a_Sorted_Matrix.md)

[⬅️ Back to Binary Search README](./README.md)