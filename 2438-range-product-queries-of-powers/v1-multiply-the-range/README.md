# 2438. Range Product Queries of Powers — v1: Multiply the range

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-product-queries-of-powers/)

## Problem

`powers` is the sorted array of the fewest powers of 2 that sum to `n`. For every query `[l, r]`, return `powers[l] · … · powers[r]` modulo `10^9 + 7`.

**Example**
```
n = 15, queries = [[0,1],[2,2],[0,3]] → [2,4,64]
n = 2, queries = [[0,0]]              → [2]
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^5` queries

## Approach: Multiply the range

> Multiply up to 30 powers for each query.

**Direct solution.** Extract the powers bit by bit and multiply modulo `10^9 + 7`.

* Time: **O(q log n)** — up to 30 factors per query.
* Space: **O(1)** — at most 30 powers.

## Project layout

| Path | Contents |
|------|----------|
| `src/power_range_products.hpp` | Solution |
| `tests/power_range_products_test.cpp` | Tests |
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

* [v2-add-the-exponents](../v2-add-the-exponents/README.md): Add the exponents (`O(log n + q)` time, `O(1)` space)
