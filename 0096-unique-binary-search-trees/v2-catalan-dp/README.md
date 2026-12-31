# 96. Unique Binary Search Trees — v2: Catalan DP

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-binary-search-trees/)

## Problem

Return the number of structurally unique BSTs that store exactly the values `1..n`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 19`

## Approach: Catalan DP

> Choosing root r splits 1..n into r−1 left values and n−r right values: G(n) = Σ G(r−1)·G(n−r) (Catalan numbers).

**DP over sizes.** `G(0) = G(1) = 1`. For each size `k`, sum over every root `r`: the left subtree holds `r - 1` values and the right
`k - r`, and any left shape combines with any right shape.

* Time: **O(n²)** — n sizes × up to n roots.
* Space: **O(n)** — the G array.

## Project layout

| Path | Contents |
|------|----------|
| `src/unique_bs_ts.hpp` | Solution |
| `tests/unique_bs_ts_test.cpp` | Tests |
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

* [v1-recursion-over-the-root](../v1-recursion-over-the-root/README.md): Recursion over the root (`O(3ⁿ)` time, `O(n)` space)
* [v3-catalan-formula](../v3-catalan-formula/README.md): Catalan formula (`O(n)` time, `O(1)` space)
