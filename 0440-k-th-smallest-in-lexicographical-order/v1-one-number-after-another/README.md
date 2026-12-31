# 440. K-th Smallest in Lexicographical Order — v1: One number after another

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

## Approach: One number after another

> Compute the next number in dictionary order k - 1 times.

**Successor.** The next number is `10x` if it exists. Otherwise go to `x + 1`; if `x` ends with 9 or equals `n`, first go up to the shorter prefix.

* Time: **O(k)** — amortized constant work per step.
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

* [v2-skip-whole-subtrees](../v2-skip-whole-subtrees/README.md): Skip whole subtrees (`O(log² n)` time, `O(1)` space)
