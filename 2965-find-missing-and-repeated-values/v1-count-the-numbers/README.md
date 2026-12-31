# 2965. Find Missing and Repeated Values — v1: Count the numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-missing-and-repeated-values/)

## Problem

An `n × n` grid contains the numbers `1 … n²`, but `a` occurs twice and `b` is missing. Return `[a, b]`.

**Example**
```
[[1,3],[2,2]]             → [2,4]
[[9,1,7],[8,9,2],[3,4,6]] → [9,5]
```

**Constraints**
* `2 <= n <= 50`

## Approach: Count the numbers

> Mark each number; the one with count 2 is repeated, the one with 0 is missing.

**Counters.** One counter for each number from 1 to n².

* Time: **O(n²)** — grid and counters.
* Space: **O(n²)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/missing_and_repeated.hpp` | Solution |
| `tests/missing_and_repeated_test.cpp` | Tests |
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

* [v2-sum-and-sum-of-squares](../v2-sum-and-sum-of-squares/README.md): Sum and sum of squares (`O(n²)` time, `O(1)` space)
