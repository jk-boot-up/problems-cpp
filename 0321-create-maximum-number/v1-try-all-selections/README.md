# 321. Create Maximum Number — v1: Try all selections

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/create-maximum-number/)

## Problem

`nums1` and `nums2` hold the digits of two numbers. Create the largest number with `k` digits taken from both, keeping the order of digits within each array. Return its digits.

**Example**
```
[3,4,6,5], [9,1,2,5,8,3], k = 5 → [9,8,6,5,3]
[6,7], [6,0,4], k = 5           → [6,7,6,0,4]
[3,9], [8,9], k = 3             → [9,8,9]
```

**Constraints**
* `1 <= m, n <= 500`, `1 <= k <= m + n`

## Approach: Try all selections

> At every step, take any later digit from one of the arrays.

**Recursion.** The largest number is the best over all next digits, from either array, followed by the best continuation. Only the largest possible next digit can be right, but it may occur in several places, and all of them are tried.

* Time: **O(2^(m + n))** — many equal digits lead to many branches.
* Space: **O(k)** — recursion depth and the current digits.

## Project layout

| Path | Contents |
|------|----------|
| `src/create_maximum_number.hpp` | Solution |
| `tests/create_maximum_number_test.cpp` | Tests |
| `tests/check.hpp` | Small test framework, no installation needed |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone project. It needs only a compiler with C++20 support (GCC 11, Clang 14 or newer).

```bash
make            # builds and runs the tests
make sanitize   # the same with the address and undefined behaviour sanitizers
```

Or with CMake:

```bash
cmake -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v2-best-subsequences-then-merge](../v2-best-subsequences-then-merge/README.md): Best subsequences, then merge (`O(k · (m + n + k²))` time, `O(m + n + k)` space)
