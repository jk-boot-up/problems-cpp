# 440. K-th Smallest in Lexicographical Order — v2: Skip whole subtrees

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-th-smallest-in-lexicographical-order/)

## Problem

Return the `k`-th smallest number from 1 to `n` when the numbers are ordered like words in a dictionary.

**Example**
```
n = 13, k = 2 → 10   (1, 10, 11, 12, 13, 2, 3, …)
n = 1, k = 1  → 1
```

**Constraints**
* `1 <= k <= n <= 10^9`

## Approach: Skip whole subtrees

> Count how many numbers share a prefix; either skip all of them or go one digit deeper.

**A tree of digits.** The children of `x` are `10x … 10x + 9`; the dictionary order visits the tree in pre-order. The numbers with prefix `x` are `x`, then `10x … 10x + 9`, then `100x …`, each cut off at `n`. If this count is at most the remaining steps, go to the sibling `x + 1`; otherwise go down to `10x`, which is one step.

* Time: **O(log² n)** — at most 9 siblings on each of the 10 levels, with a count over the levels below.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/kth_lexicographical.hpp` | Solution |
| `tests/kth_lexicographical_test.cpp` | Tests |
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

* [v1-one-number-after-another](../v1-one-number-after-another/README.md): One number after another (`O(k)` time, `O(1)` space)
