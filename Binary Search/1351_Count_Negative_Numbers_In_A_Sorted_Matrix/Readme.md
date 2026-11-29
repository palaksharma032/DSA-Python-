# 1351. Count Negative Numbers in a Sorted Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Topic](https://img.shields.io/badge/Topic-Binary%20Search%20%7C%20Matrix-orange)
![Pattern](https://img.shields.io/badge/Pattern-Boundary%20Search%20per%20Row%20%2F%20Staircase-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)

🔗 [LeetCode Problem](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)

---

## 📖 Problem in Simple Words

You are given an `m x n` grid of integers where **every row and every column is sorted in non-increasing (descending) order**.

Return the **number of negative values** in the grid.

### Examples

```
grid = [[ 4,  3,  2, -1],
        [ 3,  2,  1, -1],
        [ 1,  1, -1, -2],
        [-1, -1, -2, -3]]
```

Output: `8` (the negatives are `-1, -1, -1, -2, -1, -1, -2, -3`)

```
grid = [[3, 2],
        [1, 0]]
```

Output: `0` (zero is **not** negative)

### Constraints (the important ones)

- 1 ≤ `m`, `n` ≤ 100
- Values are between -100 and 100
- Rows **and** columns are sorted in non-increasing order

> 💡 The LeetCode follow-up asks: *can you do it in O(n + m)?* That is the staircase approach below.

---

## 🧠 Intuition (Easy Language)

### What the sorted structure tells us

Because each row is sorted from big to small, every row looks like this:

```
[ 4,  3,  2, -1 ]
   non-negatives | negatives
```

All the non-negative numbers come first, then all the negatives. So in each row there is exactly **one boundary**, the first negative. Everything after it is negative.

> **Count of negatives in a row = n - (index of first negative).**

### Idea 1: binary search each row

Finding "the first negative" in a sorted row is the same False/True boundary problem you've already seen:

```
row:         4    3    2   -1
row[i] < 0?  F    F    F    T
                           ^ first True = index 3 → 4 - 3 = 1 negative
```

Do that for every row and add up.

### Idea 2: use both sorted directions (staircase walk)

Rows **and** columns are sorted, so the boundary between non-negatives and negatives forms a **staircase**:

```
 4   3   2 | -1
 3   2   1 | -1
 1   1 | -1  -2
-1 | -1  -1  -2  -3 ...
```

Walk along that staircase from the **top-right** corner: each step either moves **left** or **down**, never back. That gives O(m + n).

---

## 🛠️ Approach 1: Binary Search on Each Row

For every row, find the first index where `row[i] < 0`.

```
lo = 0, hi = n

while lo < hi:
    mid = lo + (hi - lo) // 2
    if row[mid] >= 0:      # still non-negative, boundary is to the right
        lo = mid + 1
    else:                  # negative, might be the first one, keep it
        hi = mid

negatives_in_row = n - lo
```

- `hi = n` because a row might have **no** negatives (then `lo = n`, count = 0).
- This is the same lower-bound template as problem 35, just with the condition `row[mid] < 0` and a descending row.

---

## 🛠️ Approach 2: Staircase Walk (O(m + n))

Start at the **top-right** cell `(r = 0, c = n - 1)`.

- **If `grid[r][c] < 0`:** everything **below** it in this column is also negative (the column is descending). Add `m - r` to the count, then move **left** (`c -= 1`).
- **Else (`>= 0`):** everything to the **left** in this row is `>= grid[r][c]`, so it is non-negative. Nothing to count in this cell's row from here, so move **down** (`r += 1`).

Stop when `r == m` or `c < 0`.

### Why start at top-right (or bottom-left)?

At the top-right cell, moving **left** gives **larger or equal** values, and moving **down** gives **smaller or equal** values. That means each comparison tells us **for sure** which direction to go. At the top-left or bottom-right, both directions change values the same way, so a comparison wouldn't tell us which way to move.

### Why is it O(m + n)?

Each step moves either left (`c` decreases, at most `n` times) or down (`r` increases, at most `m` times). So there are at most `m + n` steps.

---

## 🔍 Dry Run

`grid = [[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]]`, so `m = n = 4`

### Approach 1: binary search per row

| Row | Values | First negative index (`lo`) | Negatives (`n - lo`) |
|---|---|---|---|
| 0 | `[4, 3, 2, -1]` | 3 | 1 |
| 1 | `[3, 2, 1, -1]` | 3 | 1 |
| 2 | `[1, 1, -1, -2]` | 2 | 2 |
| 3 | `[-1, -1, -2, -3]` | 0 | 4 |

Total = 1 + 1 + 2 + 4 = **8** ✅

### Approach 2: staircase walk

| Step | (r, c) | Value | Action | count |
|---|---|---|---|---|
| 1 | (0, 3) | -1 | Negative → add `m - r = 4`, move left | 4 |
| 2 | (0, 2) | 2 | Non-negative → move down | 4 |
| 3 | (1, 2) | 1 | Non-negative → move down | 4 |
| 4 | (2, 2) | -1 | Negative → add `4 - 2 = 2`, move left | 6 |
| 5 | (2, 1) | 1 | Non-negative → move down | 6 |
| 6 | (3, 1) | -1 | Negative → add `4 - 3 = 1`, move left | 7 |
| 7 | (3, 0) | -1 | Negative → add `1`, move left (`c = -1`) | 8 |
| – | stop | – | `c < 0` | **8** ✅ |

---

## 💻 Solutions (Python)

### 1. Brute force: O(m × n)

```python
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        count = 0
        for row in grid:
            for val in row:
                if val < 0:
                    count += 1
        return count
```

One-liner: `sum(val < 0 for row in grid for val in row)`

### 2. Binary search on each row: O(m log n)

```python
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        n = len(grid[0])
        count = 0

        for row in grid:
            lo, hi = 0, n
            while lo < hi:
                mid = lo + (hi - lo) // 2
                if row[mid] >= 0:
                    lo = mid + 1
                else:
                    hi = mid
            count += n - lo

        return count
```

### 3. Staircase walk: O(m + n) ✅ (answers the follow-up)

```python
class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        r, c = 0, n - 1
        count = 0

        while r < m and c >= 0:
            if grid[r][c] < 0:
                count += m - r      # whole column below (including this cell) is negative
                c -= 1
            else:
                r += 1

        return count
```

### 4. Python `bisect` (Python 3.10+)

```python
from bisect import bisect_right

class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        n = len(grid[0])
        # key=-x makes each descending row look ascending; find the first x with -x > 0, i.e. x < 0
        return sum(n - bisect_right(row, 0, key=lambda x: -x) for row in grid)
```

Good for checking your answer, but write the manual version in interviews.

---

## ⏱️ Complexity Comparison

| Approach | Time | Space | Notes |
|---|---|---|---|
| Brute force | O(m × n) | O(1) | Ignores the sorted structure |
| Binary search per row | O(m log n) | O(1) | Uses row ordering only |
| **Staircase walk** | **O(m + n)** | **O(1)** | Uses row **and** column ordering |

**Which is faster?** Compare `m log n` with `m + n`. For a square grid, `m + n` wins. If the grid has very few rows but extremely long rows (say `m = 2`, `n = 10⁶`), `m log n` (about 40 steps) beats `m + n` (about 10⁶ steps).

---

## 🧩 Pattern: Boundary Search in Sorted Rows / Staircase

> "In a sorted structure, find where the sign flips, then count everything after it."

| Pattern | Used in | Idea |
|---|---|---|
| Boundary binary search per row | 1351 (this problem) | First `True` in `F…F T…T` for each row |
| Staircase from a corner | 240 Search a 2D Matrix II, 1351 | Compare with the corner and eliminate a row or column |
| Flatten to 1D | 74 Search a 2D Matrix | Treat the matrix as a sorted list |

**Pattern recognition checklist:**

- ✅ Matrix with sorted rows (and often columns)
- ✅ "Count how many are less than / greater than / negative"
- ✅ Boundary exists in each row → binary search
- ✅ Both directions sorted → staircase walk gives O(m + n)

**Connection to earlier problems:**

| Problem | Link |
|---|---|
| 35. Search Insert Position | Same lower-bound template, applied to each row |
| 744. Smallest Letter Greater Than Target | Another "first index where condition is True" |
| 74. Search a 2D Matrix | 2D matrix, but flattened to 1D |
| 240. Search a 2D Matrix II | Staircase walk from the top-right corner |

---

## 🧪 Edge Cases

| Case | Example | Expected |
|---|---|---|
| No negatives | `[[3, 2], [1, 0]]` | `0` |
| All negatives | `[[-1, -2], [-3, -4]]` | `4` |
| Zero is not negative | `[[0, 0], [0, 0]]` | `0` |
| Single cell, negative | `[[-5]]` | `1` |
| Single cell, positive | `[[5]]` | `0` |
| Single row | `[[3, 1, -2, -4]]` | `2` |
| Single column | `[[3], [1], [-2]]` | `1` |
| Negatives only in last row | `[[2, 1], [-1, -2]]` | `2` |

---

## 🎤 Interview Questions & Answers

**Q1. What is the brute-force solution?**
Loop over every cell and count the negatives: O(m × n) time, O(1) space.

**Q2. How do you improve it using the sorted rows?**
Each row has a single boundary between non-negatives and negatives. Binary search for the first negative in each row: O(m log n).

**Q3. Can you do better?**
Yes, O(m + n) with a staircase walk, because columns are also sorted.

**Q4. Why does the staircase start from the top-right (or bottom-left)?**
From those corners, moving in one direction increases the values and moving in the other decreases them. That lets each comparison decide the direction for sure. At top-left or bottom-right, both moves go the same way (smaller or larger), so a comparison doesn't tell you which to pick.

**Q5. Why does `count += m - r` work in the staircase?**
When `grid[r][c] < 0`, every cell below it in the same column is `<=` it (columns are descending), so all of them are negative. There are `m - r` cells from row `r` down to the last row.

**Q6. Why is the staircase O(m + n)?**
Every step moves left or down and never returns, so there are at most `m + n` steps.

**Q7. When is binary search per row better than the staircase?**
When `m` is tiny and `n` is huge, `m log n` can be much smaller than `m + n`.

**Q8. Is 0 negative?**
No. The condition must be `< 0`, not `<= 0`.

**Q9. Can you speed up the binary search approach?**
Yes. Because columns are sorted too, the first-negative index never moves **right** as you go down. You can reuse the previous row's boundary as the new `hi`, which makes the total work close to O(m + n) in practice.

**Q10. What changes if the matrix were sorted in ascending order?**
Swap the logic. The negatives would come first in each row, so the count in a row becomes the index of the first non-negative. In the staircase, start from the top-left or bottom-right depending on how you want to eliminate.

**Q11. How would you count positives instead?**
Use the same boundary idea with the condition `> 0`. Or compute `m * n - negatives - zeros`.

**Q12. What if only rows are sorted, not columns?**
The staircase breaks. Use binary search per row: O(m log n).

---

## ⚠️ Common Mistakes

1. Counting zeros as negatives (`<= 0` instead of `< 0`)
2. Starting the staircase from top-left or bottom-right (no deterministic direction)
3. Using `count += 1` instead of `count += m - r` in the staircase (undercounts)
4. In binary search, setting `hi = n - 1` and missing rows that are entirely negative or entirely non-negative
5. Forgetting that rows are **descending**, so the comparison direction is flipped compared to 35 and 704
6. Returning the boundary index instead of `n - boundary`

---

## 📝 Key Takeaways

- Each row is `non-negatives … negatives`, so there is one boundary per row
- Per-row boundary search: **O(m log n)**, reusing the lower-bound template
- Staircase from the **top-right**: **O(m + n)**, using both row and column order
- `count += m - r` counts a whole column of negatives in one step
- Zero is not negative

---

## 🔗 Related Problems

- [704. Binary Search](./704_Binary_Search.md)
- [35. Search Insert Position](./35_Search_Insert_Position.md)
- [744. Find Smallest Letter Greater Than Target](./744_Find_Smallest_Letter_Greater_Than_Target.md)
- 74. Search a 2D Matrix
- 240. Search a 2D Matrix II

[⬅️ Back to Binary Search README](./README.md)