# 321. Create Maximum Number — v2: Best subsequences, then merge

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

## Approach: Best subsequences, then merge

> Decide how many digits come from each array, take the largest subsequence of each, and merge them.

**Three parts.** For every split `i + (k - i)`: the largest subsequence of a given length comes from a falling stack that may only drop as many digits as can be spared. When merging, always take from the array whose *remaining* digits are larger as a whole, because on ties the later digits decide. Keep the largest result.

* Time: **O(k · (m + n + k²))** — for each split two stacks and a merge whose comparisons can take O(k) each.
* Space: **O(m + n + k)** — the subsequences and the result.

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

* [v1-try-all-selections](../v1-try-all-selections/README.md): Try all selections (`O(2^(m + n))` time, `O(k)` space)
