# 100. Same Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen)
![Topic](https://img.shields.io/badge/Topic-Trees%20%7C%20DFS-orange)
![Pattern](https://img.shields.io/badge/Pattern-Simultaneous%20Tree%20Traversal-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)

🔗 [LeetCode Problem](https://leetcode.com/problems/same-tree/)

---

## 📖 Problem in Simple Words

You are given the roots of **two binary trees**, `p` and `q`.

Return `True` if the trees are **the same**, otherwise `False`.

Two trees are the same when **both** of these are true:

1. They have **exactly the same shape** (same structure)
2. Every pair of matching nodes holds the **same value**

### Examples

```
Example 1                 Example 2                 Example 3

p:   1      q:   1        p:   1      q:   1        p:   1      q:   1
    / \         / \           /             \           / \         / \
   2   3       2   3         2               2         2   1       1   2

Output: True              Output: False             Output: False
```

| Example | Why |
|---|---|
| 1 | Same shape, same values at every position |
| 2 | Same values, but `2` is the **left** child in `p` and the **right** child in `q` (different structure) |
| 3 | Same shape, but the values at the leaves are swapped (different values) |

### Constraints (the important ones)

- Number of nodes in each tree is between **0 and 100**
- Node values are between -10⁴ and 10⁴
- A tree can be **empty** (`None`)

> 💡 "Compare two trees node by node" is a signal for **recursion**: a tree is the same as another tree if the roots match **and** both subtrees match.

---

## 🧠 Intuition (Easy Language)

Imagine you have two family trees on paper and you want to know if they are identical.

You would compare them **together, in lock-step**:

1. Look at the two top people. Are they the same name?
2. Look at the left children of both. Are those two families identical?
3. Look at the right children of both. Are those two families identical?

If all three answers are yes, the trees are identical.

That is **recursion**: the big question ("are these trees the same?") is made of the same smaller question asked on the left and right subtrees.

### The four cases at every pair of nodes

| Situation | Answer |
|---|---|
| **Both** nodes are `None` | ✅ `True` (two empty spots match) |
| **Only one** node is `None` | ❌ `False` (shapes differ) |
| Both exist but the **values differ** | ❌ `False` |
| Both exist with the **same value** | Check left pair **and** right pair |

---

## 🛠️ Approach: Recursive DFS

```
def isSameTree(p, q):
    if p is None and q is None:       # both empty
        return True
    if p is None or q is None:        # only one is empty
        return False
    if p.val != q.val:                # values differ
        return False
    return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
```

### Why this order of checks?

1. **Both `None` first.** This is the **base case** that ends the recursion.
2. **Then "one is `None`".** After the first check, if either is `None`, the other must be a real node, so the trees differ.
3. **Only now compare values.** If we compared `p.val` before checking for `None`, we'd get an `AttributeError` on `None`.

### Why `and` between the two recursive calls?

Both subtrees must match. Python's `and` also **short-circuits**: if the left subtrees already differ, it never checks the right subtrees, so we stop as soon as we find a mismatch.

---

## 🔍 Dry Run

**Example 2:** `p = [1, 2]`, `q = [1, null, 2]` → expected `False`

```
p:   1          q:   1
    /                 \
   2                   2
```

| Call | p | q | Check | Result |
|---|---|---|---|---|
| 1 | node 1 | node 1 | Both exist, values equal (1 = 1) → compare children | go deeper |
| 2 | `p.left` = node 2 | `q.left` = `None` | Only one is `None` | **False** |

`isSameTree(left, left)` returned `False`, so the `and` short-circuits. The final answer is **False** ✅ (right subtrees are never checked).

**Example 1:** `p = [1, 2, 3]`, `q = [1, 2, 3]` → expected `True`

| Call | p | q | Result |
|---|---|---|---|
| root | 1 | 1 | values equal → check children |
| left | 2 | 2 | equal → check its children |
| left.left | `None` | `None` | both `None` → **True** |
| left.right | `None` | `None` | both `None` → **True** |
| right | 3 | 3 | equal → check its children |
| right.left | `None` | `None` | **True** |
| right.right | `None` | `None` | **True** |

Every comparison returned `True`, so the final answer is **True** ✅

---

## 💻 Solutions (Python)

The `TreeNode` class (provided by LeetCode):

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

### 1. Recursive DFS (preferred)

```python
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
```

### 2. Shorter version (same logic)

```python
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p or not q:
            return p is q

        return (
            p.val == q.val
            and self.isSameTree(p.left, q.left)
            and self.isSameTree(p.right, q.right)
        )
```

`p is q` is `True` only when both are `None` (the only case where `not p or not q` holds and the trees can still match).

### 3. Iterative (using a stack)

```python
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        stack = [(p, q)]

        while stack:
            a, b = stack.pop()

            if not a and not b:
                continue
            if not a or not b or a.val != b.val:
                return False

            stack.append((a.left, b.left))
            stack.append((a.right, b.right))

        return True
```

Replace `stack.pop()` with a `deque` and `popleft()` to make it **BFS** (level by level). Both work.

---

## ⏱️ Complexity

| Approach | Time | Space |
|---|---|---|
| Recursive DFS | O(n) | O(h) call stack |
| Iterative (stack / queue) | O(n) | O(h) for DFS, O(w) for BFS |

- `n` = number of nodes in the **smaller** tree (we stop at the first mismatch)
- `h` = tree height: O(log n) for a balanced tree, **O(n)** for a skewed tree (like a linked list)
- `w` = maximum width of the tree

**Why O(n) time?** Each node pair is visited at most once.

---

## 🧩 Pattern: Simultaneous Tree Traversal (DFS in Lock-Step)

> "Walk two trees at the same time and compare the nodes at matching positions."

Whenever the problem compares or combines **two trees**, pass **two pointers** into the recursion and move them together.

| Problem | How the same idea is used |
|---|---|
| **100. Same Tree** | Compare `p.left` with `q.left` and `p.right` with `q.right` |
| **101. Symmetric Tree** | Same, but **mirrored**: compare `p.left` with `q.right` and `p.right` with `q.left` |
| **572. Subtree of Another Tree** | At every node of the big tree, call `isSameTree` against the small tree |
| **617. Merge Two Binary Trees** | Walk both trees together and add the values |
| **226. Invert Binary Tree** | Swap children (single tree, same recursive thinking) |
| **104. Maximum Depth of Binary Tree** | Basic recursion on a tree: `1 + max(left, right)` |

**Pattern recognition checklist:**

- ✅ Input is **two trees** (or one tree compared with its own mirror)
- ✅ The answer depends on **both structure and values**
- ✅ Same question repeats on left and right subtrees → **recursion**
- ✅ `None` handling is the heart of the problem

**Universal recursion template for trees:**

```
1. Base case(s): usually a null node
2. Check the current node(s)
3. Recurse on left and right
4. Combine the answers (and / or / + / max)
```

---

## 🧪 Edge Cases

| Case | Example | Expected |
|---|---|---|
| Both trees empty | `[]` and `[]` | `True` |
| One tree empty | `[]` and `[1]` | `False` |
| Single nodes, equal | `[1]` and `[1]` | `True` |
| Single nodes, different | `[1]` and `[2]` | `False` |
| Same values, different shape | `[1,2]` and `[1,null,2]` | `False` |
| Same shape, different leaf value | `[1,2,1]` and `[1,1,2]` | `False` |
| Same values at root, different deep node | one leaf differs at the bottom | `False` |
| Skewed trees (like linked lists) | 100 nodes in a line | works, depth 100 |

---

## 🎤 Interview Questions & Answers

**Q1. What is the approach?**
Recursively compare the two trees at the same time. They are equal if both roots have the same value **and** the left subtrees are equal **and** the right subtrees are equal.

**Q2. What are the base cases?**
Both `None` → `True`. Exactly one `None` → `False`.

**Q3. Why check `None` before comparing values?**
Accessing `.val` on `None` raises an `AttributeError`. Checking for `None` first protects the comparison.

**Q4. What is the time and space complexity?**
Time O(n), where `n` is the number of nodes (at most the smaller tree, since we stop at the first difference). Space O(h) for the recursion stack: O(log n) balanced, O(n) skewed.

**Q5. Why not just compare the nodes with `p == q`?**
By default Python compares object **identity** (are they the same object in memory), not their contents. Two separate trees with equal values are different objects, so `p == q` would be `False`. We have to compare values and structure manually.

**Q6. Does it check structure and values, or just values?**
Both. Matching `None` against a real node catches **structure** differences, and `p.val != q.val` catches **value** differences.

**Q7. Can you do it without recursion?**
Yes. Use a stack (DFS) or a queue (BFS) of `(node_p, node_q)` pairs. Pop a pair, compare, push the child pairs.

**Q8. DFS or BFS: which is better here?**
Both are O(n). DFS uses O(h) space, BFS uses O(w). For a very tall skinny tree, BFS uses less memory; for a very wide tree, DFS does. Recursive DFS is the simplest to write and explain.

**Q9. What about very deep trees and Python's recursion limit?**
Python's default recursion limit is about 1000. Here the tree has at most 100 nodes, so recursion is safe. For very deep trees, use the iterative version.

**Q10. Can you solve it by converting trees to strings?**
Yes: serialize both trees (preorder with explicit `null` markers) and compare the strings. It's O(n) time and O(n) space, and you **must** include null markers; otherwise `[1,2]` and `[1,null,2]` would look the same. The recursive solution uses less space.

**Q11. Does the order of traversal matter?**
Not for correctness, as long as both trees are walked in the **same order** at the same time.

**Q12. How is this related to Symmetric Tree (101)?**
Symmetric Tree compares a tree with its **mirror image**. It's the same code with the children crossed: `left` vs `right` and `right` vs `left`.

**Q13. How would you use this to solve Subtree of Another Tree (572)?**
At every node of the bigger tree, call `isSameTree(node, subRoot)`. If any call returns `True`, the subtree exists.

---

## ⚠️ Common Mistakes

1. Comparing `p.val` and `q.val` **before** checking for `None` → `AttributeError`
2. Forgetting the "one is `None`" case, so only values are compared and shape differences are missed
3. Returning `True` for the recursive calls without combining them with `and`
4. Using `or` instead of `and` between left and right results
5. Using `p == q` and expecting a value comparison
6. Writing `if p and q and p.val == q.val` and returning `True` otherwise (incorrectly returns `True` when one is `None`)

---

## 📝 Key Takeaways

- Two trees are the same if **roots match** and **left subtrees match** and **right subtrees match**
- Handle `None` first: **both `None` → True**, **one `None` → False**
- Walk both trees **together** with two pointers
- `and` short-circuits, so the search stops at the first mismatch
- This is the foundation for Symmetric Tree (101), Subtree of Another Tree (572) and Merge Two Binary Trees (617)

---

## 🔗 Related Problems

- 101. Symmetric Tree
- 572. Subtree of Another Tree
- 617. Merge Two Binary Trees
- 226. Invert Binary Tree
- 104. Maximum Depth of Binary Tree

[⬅️ Back to Trees](./README.md)