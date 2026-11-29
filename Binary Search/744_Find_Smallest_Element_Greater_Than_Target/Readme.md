# 744. Find Smallest Letter Greater Than Target

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Topic](https://img.shields.io/badge/Topic-Binary%20Search-orange)
![Pattern](https://img.shields.io/badge/Pattern-Upper%20Bound-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)

🔗 [LeetCode Problem](https://leetcode.com/problems/find-smallest-letter-greater-than-target/)

---

## 📖 Problem in Simple Words

You are given a **sorted** list of lowercase letters `letters` (it may contain duplicates) and a single letter `target`.

Return the **smallest letter in the list that is strictly greater than `target`**.

The list is **circular**: if no letter is greater than `target`, wrap around and return the **first** letter of the list.

### Examples

| Input | Output | Why |
|---|---|---|
| `letters = ["c","f","j"]`, `target = "a"` | `"c"` | `c` is the smallest letter greater than `a` |
| `letters = ["c","f","j"]`, `target = "c"` | `"f"` | Must be **strictly** greater, so `c` itself doesn't count |
| `letters = ["x","x","y","y"]`, `target = "z"` | `"x"` | Nothing is greater than `z`, so wrap around to the first letter |

### Constraints (the important ones)

- `letters` is sorted in **non-decreasing** order (duplicates allowed)
- Contains at least two different letters
- All characters are lowercase English letters

> 💡 Clues for binary search: **"sorted"** and "smallest value greater than something". This is a classic **upper bound** problem with a wrap-around twist.

---

## 🧠 Intuition (Easy Language)

Think of an alphabetical line of people holding letter cards, and you want to find **the first person whose card is strictly after `target`** in the alphabet.

> **Find the first index `i` such that `letters[i] > target`.**

- If such an index exists, the letter there is the answer.
- If **every** letter is `<= target`, no such index exists. The "first greater" position is `len(letters)`, one step past the end. Because the list is circular, that wraps to **index 0**.

### The False/True view

```
letters:          c    f    f    j          target = "f"
letters[i] > f?:  F    F    F    T
                                 ^ first True = index 3 → "j"
```

The sequence is always `F F F ... T T T`, so we binary search for the **first True**.

```
letters:          c    f    j               target = "j"
letters[i] > j?:  F    F    F      (no True at all)
                                 ^ index 3 = len(letters) → wrap to index 0 → "c"
```

---

## 🛠️ Approach (Upper Bound + Wrap-Around)

Search over `[0, len(letters)]` for the first index where `letters[i] > target`.

```
lo = 0, hi = len(letters)

while lo < hi:
    mid = lo + (hi - lo) // 2
    if letters[mid] <= target:     # mid is too small (or equal), go right
        lo = mid + 1
    else:                          # mid is greater, might be the answer, keep it
        hi = mid

return letters[lo % len(letters)]  # wrap around if lo == len(letters)
```

### Why `<=` and not `<`?

The problem says **strictly greater**. If `letters[mid] == target`, that letter is **not** valid, so we must move right. Using `<` here would stop on the target itself (that's lower bound, used in problem 35).

### Why does `hi` start at `len(letters)`?

The answer can be "past the end" when `target >= letters[-1]`. The range of possible answers is `[0, len(letters)]`.

### Why `lo % len(letters)`?

If `lo == len(letters)`, then `lo % len(letters) == 0`, which gives the first letter (wrap-around). For any other `lo`, the modulo changes nothing.

### Why do duplicates not break it?

With `["x","x","y","y"]` and target `"x"`, both `x`'s satisfy `<= target`, so the search keeps moving right until it reaches the first `y`. Upper bound naturally skips **all** copies of the target.

---

## 🔍 Dry Run

`letters = ["c", "f", "j"]`

**Target = "c"** (present, answer is the next letter)

| Step | lo | hi | mid | letters[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | f | f > c → `hi = 1` |
| 2 | 0 | 1 | 0 | c | c <= c → `lo = 1` |
| 3 | 1 | 1 | – | – | `lo == hi` → `letters[1]` = **"f"** ✅ |

**Target = "a"** (smaller than everything)

| Step | lo | hi | mid | letters[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | f | f > a → `hi = 1` |
| 2 | 0 | 1 | 0 | c | c > a → `hi = 0` |
| 3 | 0 | 0 | – | – | `lo == hi` → `letters[0]` = **"c"** ✅ |

**Target = "j"** (wrap-around)

| Step | lo | hi | mid | letters[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 | f | f <= j → `lo = 2` |
| 2 | 2 | 3 | 2 | j | j <= j → `lo = 3` |
| 3 | 3 | 3 | – | – | `lo == len` → `letters[3 % 3]` = `letters[0]` = **"c"** ✅ |

---

## 💻 Solutions (Python)

### 1. Upper bound with modulo (preferred)

```python
class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        lo, hi = 0, len(letters)

        while lo < hi:
            mid = lo + (hi - lo) // 2

            if letters[mid] <= target:
                lo = mid + 1
            else:
                hi = mid

        return letters[lo % len(letters)]
```

### 2. Explicit wrap-around check (same idea, more readable)

```python
class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        # If target is >= the largest letter, nothing is greater: wrap around
        if target >= letters[-1]:
            return letters[0]

        lo, hi = 0, len(letters) - 1

        while lo < hi:
            mid = lo + (hi - lo) // 2
            if letters[mid] <= target:
                lo = mid + 1
            else:
                hi = mid

        return letters[lo]
```

Here the early check guarantees an answer exists inside the array, so `hi` can start at `len(letters) - 1`.

### 3. Python built-in

```python
from bisect import bisect_right

class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        return letters[bisect_right(letters, target) % len(letters)]
```

`bisect_right` is the upper bound function: the first index with `letters[i] > target`.

### 4. Brute force (for comparison)

```python
class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        for ch in letters:
            if ch > target:
                return ch
        return letters[0]
```

---

## ⏱️ Complexity

| Approach | Time | Space |
|---|---|---|
| Brute force | O(n) | O(1) |
| **Binary search** | **O(log n)** | **O(1)** |

**Why O(log n)?** The range `[lo, hi)` halves every iteration.
**Why O(1) space?** Only `lo`, `hi`, `mid` are stored.

---

## 🧩 Pattern: Upper Bound Binary Search

> "Find the **first index** whose value is **strictly greater** than the target."

| | 35 Search Insert Position | 744 Smallest Letter Greater |
|---|---|---|
| Pattern | Lower bound | **Upper bound** |
| Finds | First index with `nums[i] >= target` | First index with `letters[i] > target` |
| Move right when | `nums[mid] < target` | `letters[mid] <= target` |
| Else | `hi = mid` | `hi = mid` |
| If nothing qualifies | Return `len(nums)` (insert at end) | Wrap around to index `0` |
| Duplicates | Returns first copy | Skips **all** copies of the target |

The only difference between the two templates is **`<` vs `<=`**.

**Pattern recognition checklist:**

- ✅ Sorted data
- ✅ "Smallest value greater than X", "next greater", "strictly after"
- ✅ Answer might be **outside** the array (wrap-around or `len`)
- ✅ Duplicates are present

**Related problems using the same idea:**

| Problem | Connection |
|---|---|
| 35. Search Insert Position | Lower bound (`>=`) |
| 34. First and Last Position | Lower bound for first, upper bound `- 1` for last |
| 278. First Bad Version | First True in `F…F T…T` |
| 2300. Successful Pairs of Spells and Potions | Upper/lower bound on sorted potions |
| 1351. Count Negative Numbers in a Sorted Matrix | Boundary search per row |

---

## 🧪 Edge Cases

| Case | Example | Expected |
|---|---|---|
| Target smaller than all | `["c","f","j"], "a"` | `"c"` |
| Target equals first | `["c","f","j"], "c"` | `"f"` |
| Target in a gap | `["c","f","j"], "d"` | `"f"` |
| Target equals last | `["c","f","j"], "j"` | `"c"` (wrap) |
| Target larger than all | `["c","f","j"], "z"` | `"c"` (wrap) |
| Duplicates of the target | `["a","b","b","b","d"], "b"` | `"d"` |
| Duplicates of the last letter | `["x","x","y","y"], "y"` | `"x"` (wrap) |

---

## 🎤 Interview Questions & Answers

**Q1. Why binary search and not a linear scan?**
The array is sorted, and the problem is "first element greater than X". Binary search does it in O(log n) instead of O(n).

**Q2. What is the difference between lower bound and upper bound?**

| | Condition to move right | Returns |
|---|---|---|
| Lower bound | `nums[mid] < target` | First index with `nums[i] >= target` |
| Upper bound | `nums[mid] <= target` | First index with `nums[i] > target` |

This problem needs the **upper bound** because the next letter must be *strictly* greater.

**Q3. What happens if you use lower bound by mistake?**
For `["c","f","j"]` and target `"c"`, lower bound returns index 0 (`"c"` itself), but the correct answer is `"f"`.

**Q4. How do you handle the wrap-around?**
Either `letters[lo % len(letters)]` or an early return `if target >= letters[-1]: return letters[0]`.

**Q5. Why is the search range `[0, len(letters)]` in the first solution?**
Because "no greater letter" corresponds to index `len(letters)`. Including it as a possible answer lets the same loop handle that case; the modulo then converts it to 0.

**Q6. Do duplicates cause problems?**
No. Because we move right on `<=`, every copy of the target (and anything smaller) is skipped.

**Q7. Can we compare characters directly in Python?**
Yes. Strings compare lexicographically, so `"a" < "b"` is `True`. For single lowercase characters this matches alphabetical order. In C++/Java, `char` comparison also uses ASCII values.

**Q8. What if the list were not circular?**
Return `-1` or `None` when `lo == len(letters)` instead of wrapping.

**Q9. What if the list were sorted in descending order?**
Reverse the comparison, or reverse the list first. Be careful that "next greater" then becomes "previous in the list".

**Q10. Could you solve it with a hash set?**
You could check `target + 1`, `target + 2`, … up to 26 letters, which is O(26) = O(1). It's valid because the alphabet is small, but binary search generalizes to any sorted data.

**Q11. Which built-in function solves this?**
`bisect_right(letters, target)`, then `% len(letters)`.

---

## ⚠️ Common Mistakes

1. Using `<` instead of `<=` → returns the target itself (lower bound instead of upper bound)
2. Starting with `hi = len(letters) - 1` without the early wrap-around check → fails when no letter is greater
3. Forgetting the wrap-around (returning `letters[len(letters)]` → `IndexError`)
4. Returning an index instead of the letter
5. Stopping at the first match of `target` like in 704

---

## 📝 Key Takeaways

- "Next strictly greater" = **upper bound**: first index where `letters[i] > target`
- Move right when `letters[mid] <= target`; otherwise `hi = mid`
- Search range is `[0, len]` because the answer can be past the end
- Wrap-around → `lo % len(letters)`
- Lower bound vs upper bound differs by **just `<` vs `<=`**

---

## 🔗 Related Problems

- [704. Binary Search](./704_Binary_Search.md)
- [35. Search Insert Position](./35_Search_Insert_Position.md)
- [34. Find First and Last Position of Element in Sorted Array](./34_first_last_position.py)
- [278. First Bad Version](./278_first_bad_version.py)

[⬅️ Back to Binary Search README](./README.md)