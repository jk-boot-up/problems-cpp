# 645. Set Mismatch — v2: Counting array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/set-mismatch/)

## Problem

A set held `1..n`, but one number was duplicated, replacing another. Given the resulting array `nums`, return `[duplicate, missing]`.

**Example**
```
[1,2,2,4] → [2,3],   [1,1] → [1,2]
```

**Constraints**
* `2 <= n <= 10^4`

## Approach: Counting array

> Count occurrences of 1..n: the value seen twice is the duplicate, the value seen zero times is missing.

**Counts.** `count[v]` for each value; the one with count 2 is the duplicate, the one with count 0 is missing.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the count array.

## Project layout

| Path | Contents |
|------|----------|
| `src/set_mismatch.hpp` | Solution |
| `tests/set_mismatch_test.cpp` | Tests |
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

* [v1-count-each-number-by-a-search](../v1-count-each-number-by-a-search/README.md): Count each number by a search (`O(n²)` time, `O(1)` space)
* [v3-sums-and-squares](../v3-sums-and-squares/README.md): Sums and squares (`O(n)` time, `O(1)` space)
